"""Vercel serverless function: fetch YouTube captions as a transcript.

YouTube blocks many datacenter IPs, so this tries several routes:
  1. youtube-transcript-api (optionally through a Webshare proxy if
     WEBSHARE_USER / WEBSHARE_PASS env vars are set)
  2. YouTube InnerTube API with the Android client
  3. Public Invidious mirror instances
"""

import json
import os
import re
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler

YOUTUBE_ID_RE = re.compile(
    r"(?:youtube\.com/(?:watch\?v=|shorts/|live/|embed/)|youtu\.be/)([A-Za-z0-9_-]{11})"
)

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")


def http_get(url, headers=None, timeout=12):
    req = urllib.request.Request(url, headers={"User-Agent": UA, **(headers or {})})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", errors="replace")


def http_post_json(url, payload, headers=None, timeout=12):
    body = json.dumps(payload).encode()
    req = urllib.request.Request(url, data=body, headers={
        "User-Agent": UA, "Content-Type": "application/json", **(headers or {})})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8", errors="replace"))


# ----------------------------------------------------------------- parsers

def parse_json3(raw):
    data = json.loads(raw)
    segs = []
    for ev in data.get("events", []):
        if "segs" not in ev:
            continue
        text = "".join(s.get("utf8", "") for s in ev["segs"]).replace("\n", " ").strip()
        if not text:
            continue
        start = ev.get("tStartMs", 0) / 1000.0
        dur = ev.get("dDurationMs", 0) / 1000.0
        segs.append({"start": round(start, 3), "end": round(start + dur, 3),
                     "text": text})
    return segs


VTT_TIME_RE = re.compile(
    r"(?:(\d+):)?(\d{2}):(\d{2})[.,](\d{3})\s*-->\s*(?:(\d+):)?(\d{2}):(\d{2})[.,](\d{3})"
)


def parse_vtt(raw):
    def ts(h, m, s, ms):
        return int(h or 0) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000.0

    segs, cur = [], None
    for line in raw.splitlines():
        line = line.strip()
        m = VTT_TIME_RE.search(line)
        if m:
            if cur and cur["text"]:
                segs.append(cur)
            g = m.groups()
            cur = {"start": round(ts(*g[:4]), 3), "end": round(ts(*g[4:]), 3),
                   "text": ""}
        elif cur is not None and line and "-->" not in line and not line.isdigit() \
                and line != "WEBVTT" and not line.startswith(("Kind:", "Language:", "NOTE")):
            clean = re.sub(r"<[^>]+>", "", line).strip()
            if clean:
                cur["text"] = (cur["text"] + " " + clean).strip()
    if cur and cur["text"]:
        segs.append(cur)
    out = []
    for s in segs:  # merge rolling duplicate lines from auto-captions
        if out and s["text"] == out[-1]["text"]:
            out[-1]["end"] = s["end"]
        else:
            out.append(s)
    return out


def pick_track(tracks, lang, lang_key, url_key):
    """Pick best caption track: requested lang > en > first."""
    if not tracks:
        return None
    def by_lang(code):
        for t in tracks:
            c = (t.get(lang_key) or "").lower()
            if c == code or c.startswith(code + "-"):
                return t
        return None
    chosen = None
    if lang and lang != "auto":
        chosen = by_lang(lang.lower())
    chosen = chosen or by_lang("en") or tracks[0]
    return chosen if chosen.get(url_key) else None


# ------------------------------------------------------------- route 1: API

def via_transcript_api(video_id, lang):
    from youtube_transcript_api import YouTubeTranscriptApi
    from youtube_transcript_api.proxies import WebshareProxyConfig

    kwargs = {}
    if os.environ.get("WEBSHARE_USER") and os.environ.get("WEBSHARE_PASS"):
        kwargs["proxy_config"] = WebshareProxyConfig(
            proxy_username=os.environ["WEBSHARE_USER"],
            proxy_password=os.environ["WEBSHARE_PASS"])
    api = YouTubeTranscriptApi(**kwargs)
    prefs = [lang, "en"] if lang and lang != "auto" else ["en"]
    tlist = api.list(video_id)
    transcript = None
    try:
        transcript = tlist.find_transcript(prefs)
    except Exception:
        for t in tlist:
            transcript = t
            if not t.is_generated:
                break
    if transcript is None:
        return None, None
    fetched = transcript.fetch()
    segs = [{"start": round(s.start, 3), "end": round(s.start + s.duration, 3),
             "text": s.text} for s in fetched]
    return segs, transcript.language_code


# -------------------------------------------------------- route 2: InnerTube

INNERTUBE_CLIENTS = [
    ({"clientName": "ANDROID", "clientVersion": "20.10.38",
      "androidSdkVersion": 30, "hl": "en"}, "3"),
    ({"clientName": "IOS", "clientVersion": "20.10.4",
      "deviceMake": "Apple", "deviceModel": "iPhone16,2",
      "osName": "iPhone", "osVersion": "18.3.2.22D82", "hl": "en"}, "5"),
    ({"clientName": "TVHTML5_SIMPLY_EMBEDDED_PLAYER",
      "clientVersion": "2.0", "hl": "en"}, "85"),
]


def via_innertube(video_id, lang):
    last_err = None
    for client, client_id in INNERTUBE_CLIENTS:
        try:
            payload = {
                "context": {"client": client},
                "videoId": video_id,
                "contentCheckOk": True, "racyCheckOk": True,
            }
            if client_id == "85":
                payload["context"]["thirdParty"] = {
                    "embedUrl": "https://www.youtube.com/"}
            data = http_post_json(
                "https://www.youtube.com/youtubei/v1/player?prettyPrint=false",
                payload,
                headers={"X-Youtube-Client-Name": client_id,
                         "X-Youtube-Client-Version": client["clientVersion"]})
            status = data.get("playabilityStatus", {}).get("status")
            if status != "OK":
                raise RuntimeError(
                    f"{client['clientName']} playability: {status}")
            tracks = (data.get("captions", {})
                      .get("playerCaptionsTracklistRenderer", {})
                      .get("captionTracks", []))
            if not tracks:
                raise LookupError("NoTranscriptFound")  # playable, no captions
            track = pick_track(tracks, lang, "languageCode", "baseUrl")
            if not track:
                return None, None
            cap_url = track["baseUrl"]
            cap_url += ("&" if "?" in cap_url else "?") + "fmt=json3"
            segs = parse_json3(http_get(cap_url, timeout=25))
            return (segs or None), track.get("languageCode")
        except LookupError:
            raise
        except Exception as e:
            last_err = e
    raise last_err or RuntimeError("all innertube clients failed")


# -------------------------------------------------------- route 3: Invidious

INVIDIOUS_INSTANCES = [
    "https://inv.nadeko.net",
    "https://inv.zzls.xyz",
    "https://invidious.nerdvpn.de",
    "https://yewtu.be",
]


def via_invidious(video_id, lang):
    errors = []
    for base in INVIDIOUS_INSTANCES:
        try:
            raw = http_get(f"{base}/api/v1/captions/{video_id}", timeout=8)
            data = json.loads(raw)
            tracks = data.get("captions", [])
            track = pick_track(tracks, lang, "languageCode", "url")
            if not track:
                errors.append(f"{base}: no track")
                continue
            cap_url = track["url"]
            if cap_url.startswith("/"):
                cap_url = base + cap_url
            segs = parse_vtt(http_get(cap_url, timeout=25))
            if segs:
                return segs, track.get("languageCode")
            errors.append(f"{base}: empty vtt")
        except Exception as e:
            errors.append(f"{base}: {type(e).__name__}")
    raise RuntimeError("; ".join(errors) or "no instances")


# ------------------------------------------------------------------- handler

def get_title(url):
    try:
        oembed = ("https://www.youtube.com/oembed?format=json&url="
                  + urllib.parse.quote(url, safe=""))
        return json.loads(http_get(oembed, timeout=8)).get("title")
    except Exception:
        return None


class handler(BaseHTTPRequestHandler):

    def _send(self, code, payload):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        try:
            length = int(self.headers.get("Content-Length", 0))
            data = json.loads(self.rfile.read(length) or b"{}")
        except Exception:
            return self._send(400, {"error": "Invalid request."})

        url = (data.get("url") or "").strip()
        lang = data.get("language") or "auto"

        m = YOUTUBE_ID_RE.search(url)
        if not m:
            return self._send(400, {
                "error": "Please paste a valid YouTube link (youtube.com or "
                         "youtu.be). For other sites, local files, or videos "
                         "without captions, use the desktop app."})
        video_id = m.group(1)

        segments, cap_lang, route = None, None, None
        no_captions = False
        attempts = []
        for name, fn in (("api", via_transcript_api),
                         ("innertube", via_innertube),
                         ("invidious", via_invidious)):
            try:
                segments, cap_lang = fn(video_id, lang)
                if segments:
                    route = name
                    break
                attempts.append(f"{name}: empty")
            except Exception as e:
                ename = type(e).__name__
                attempts.append(f"{name}: {ename}: {str(e)[:120]}")
                # only these mean the video genuinely has no captions
                if ename in ("TranscriptsDisabled", "NoTranscriptAvailable") \
                        or "NoTranscriptFound" in (ename, str(e)):
                    no_captions = True
                continue

        if not segments:
            if no_captions:
                return self._send(404, {
                    "error": "This video appears to have no captions/subtitles "
                             "on YouTube. Use the desktop app to transcribe it "
                             "with AI instead.",
                    "attempts": attempts})
            return self._send(502, {
                "error": "YouTube is currently blocking this server's requests "
                         "(this happens with cloud servers). Please try again "
                         "shortly, or use the desktop app — it always works.",
                "attempts": attempts})

        self._send(200, {
            "title": get_title(url),
            "language": cap_lang,
            "route": route,
            "segments": segments,
        })
