"""
Video Transcriber — paste a link (YouTube or most video sites), get a transcript.
No upload needed. Handles very long videos (20+ hours).

Strategy:
  1. Try existing captions/subtitles (instant, even for 20-hour videos).
  2. If none exist, download the audio and transcribe with faster-whisper AI.

Run:  python app.py   then open http://localhost:5000
"""

import json
import os
import re
import threading
import time
import urllib.request
import uuid

from flask import Flask, jsonify, render_template, request, send_file

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
JOBS_DIR = os.path.join(BASE_DIR, "jobs")
os.makedirs(JOBS_DIR, exist_ok=True)

app = Flask(__name__)

# In-memory job registry: job_id -> dict
JOBS = {}
JOBS_LOCK = threading.Lock()

WHISPER_AVAILABLE = None  # decided lazily on first use


# --------------------------------------------------------------------------
# Helpers
# --------------------------------------------------------------------------

def new_job(url, options, kind="url"):
    job_id = uuid.uuid4().hex[:12]
    job = {
        "id": job_id,
        "kind": kind,               # url | file
        "url": url,
        "options": options,
        "status": "queued",        # queued | working | done | error
        "stage": "Queued",
        "percent": 0,
        "detail": "",
        "error": None,
        "title": None,
        "duration": None,
        "method": None,            # captions | whisper
        "created": time.time(),
        "segments_done": 0,
    }
    with JOBS_LOCK:
        JOBS[job_id] = job
    return job


def update(job, **kw):
    with JOBS_LOCK:
        job.update(kw)


def sanitize_title(title):
    safe = re.sub(r'[<>:"/\\|?*\x00-\x1f]', "", title or "").strip(" .")
    return re.sub(r"\s+", " ", safe)[:70].strip()


def job_dir(job):
    d = job.get("dir") or os.path.join(JOBS_DIR, job["id"])
    os.makedirs(d, exist_ok=True)
    return d


def job_path(job, name):
    return os.path.join(job_dir(job), name)


def set_job_title(job, title):
    """Store the title and rename the job folder to something readable."""
    update(job, title=title)
    safe = sanitize_title(title)
    if not safe or job.get("dir"):
        return
    stamp = time.strftime("%Y-%m-%d %H.%M", time.localtime(job["created"]))
    new_dir = os.path.join(JOBS_DIR, f"{stamp} - {safe}")
    n, base = 2, new_dir
    while os.path.exists(new_dir):
        new_dir = f"{base} ({n})"
        n += 1
    old = os.path.join(JOBS_DIR, job["id"])
    try:
        if os.path.isdir(old):
            os.rename(old, new_dir)
        else:
            os.makedirs(new_dir, exist_ok=True)
        update(job, dir=new_dir)
    except OSError:
        pass  # folder in use — keep the id-based name


def fmt_ts_srt(seconds):
    ms = int(round(seconds * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def fmt_ts_clock(seconds):
    s = int(seconds)
    h, s = divmod(s, 3600)
    m, s = divmod(s, 60)
    return f"{h:d}:{m:02d}:{s:02d}" if h else f"{m:d}:{s:02d}"


def build_markdown(job, segments):
    title = job.get("title") or "Transcript"
    dur = job.get("duration")
    lines = [f"# {title}", ""]
    meta = []
    if dur:
        meta.append(f"**Length:** {fmt_ts_clock(dur)}")
    if job.get("url"):
        meta.append(f"**Source:** <{job['url']}>")
    meta.append(f"**Transcribed:** {time.strftime('%Y-%m-%d %H:%M')}")
    lines += [" · ".join(meta), "", "---", ""]
    for seg in segments:
        text = seg["text"].strip()
        if text:
            lines.append(f"**[{fmt_ts_clock(seg['start'])}]** {text}  ")
    return "\n".join(lines)


def save_outputs(job, segments):
    """segments: list of dicts {start, end, text}. Writes txt, srt, md, json."""
    txt_lines, srt_blocks = [], []
    for i, seg in enumerate(segments, 1):
        text = seg["text"].strip()
        if not text:
            continue
        txt_lines.append(f"[{fmt_ts_clock(seg['start'])}] {text}")
        srt_blocks.append(
            f"{i}\n{fmt_ts_srt(seg['start'])} --> {fmt_ts_srt(seg['end'])}\n{text}\n"
        )
    with open(job_path(job, "transcript.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(txt_lines))
    with open(job_path(job, "transcript.srt"), "w", encoding="utf-8") as f:
        f.write("\n".join(srt_blocks))
    plain = " ".join(s["text"].strip() for s in segments if s["text"].strip())
    with open(job_path(job, "transcript_plain.txt"), "w", encoding="utf-8") as f:
        f.write(plain)
    with open(job_path(job, "transcript.md"), "w", encoding="utf-8") as f:
        f.write(build_markdown(job, segments))
    with open(job_path(job, "segments.json"), "w", encoding="utf-8") as f:
        json.dump(segments, f, ensure_ascii=False)


def make_docx(job):
    """Generate transcript.docx from segments.json (created on demand)."""
    out = job_path(job, "transcript.docx")
    if os.path.exists(out):
        return out
    from docx import Document
    with open(job_path(job, "segments.json"), encoding="utf-8") as f:
        segments = json.load(f)
    doc = Document()
    doc.add_heading(job.get("title") or "Transcript", 0)
    meta = []
    if job.get("duration"):
        meta.append(f"Length: {fmt_ts_clock(job['duration'])}")
    if job.get("url"):
        meta.append(f"Source: {job['url']}")
    meta.append(f"Transcribed: {time.strftime('%Y-%m-%d %H:%M')}")
    doc.add_paragraph(" · ".join(meta))
    for seg in segments:
        text = seg["text"].strip()
        if not text:
            continue
        para = doc.add_paragraph()
        para.add_run(f"[{fmt_ts_clock(seg['start'])}] ").bold = True
        para.add_run(text)
    doc.save(out)
    return out


def make_pdf(job):
    """Generate transcript.pdf from segments.json (created on demand)."""
    out = job_path(job, "transcript.pdf")
    if os.path.exists(out):
        return out
    from fpdf import FPDF
    with open(job_path(job, "segments.json"), encoding="utf-8") as f:
        segments = json.load(f)
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    font = "helvetica"
    for name, path in (("SegoeUI", r"C:\Windows\Fonts\segoeui.ttf"),
                       ("Arial", r"C:\Windows\Fonts\arial.ttf")):
        if os.path.exists(path):
            pdf.add_font(name, fname=path)
            font = name
            break
    pdf.add_page()
    cell = {"new_x": "LMARGIN", "new_y": "NEXT"}
    pdf.set_font(font, size=16)
    pdf.multi_cell(0, 8, job.get("title") or "Transcript", **cell)
    def breakable(text, n=60):
        """Soft-split words longer than n chars so word-wrap never fails."""
        return " ".join(
            w if len(w) <= n else " ".join(w[i:i + n] for i in range(0, len(w), n))
            for w in text.split(" "))

    pdf.set_font(font, size=9)
    meta = []
    if job.get("duration"):
        meta.append(f"Length: {fmt_ts_clock(job['duration'])}")
    if job.get("url"):
        meta.append(f"Source: {job['url']}")
    pdf.multi_cell(0, 5, breakable(" · ".join(meta)), **cell)
    pdf.ln(3)
    pdf.set_font(font, size=10)
    for seg in segments:
        text = seg["text"].strip()
        if text:
            pdf.multi_cell(0, 5.5, breakable(f"[{fmt_ts_clock(seg['start'])}] {text}"),
                           **cell)
    pdf.output(out)
    return out


# --------------------------------------------------------------------------
# Caption extraction (instant path)
# --------------------------------------------------------------------------

YOUTUBE_ID_RE = re.compile(
    r"(?:youtube\.com/(?:watch\?v=|shorts/|live/|embed/)|youtu\.be/)([A-Za-z0-9_-]{11})"
)


def try_youtube_transcript_api(url, lang):
    """Fast path for YouTube using youtube-transcript-api."""
    m = YOUTUBE_ID_RE.search(url)
    if not m:
        return None
    try:
        from youtube_transcript_api import YouTubeTranscriptApi
        api = YouTubeTranscriptApi()
        prefs = [lang, "en"] if lang and lang != "auto" else ["en"]
        tlist = api.list(m.group(1))
        transcript = None
        try:
            transcript = tlist.find_transcript(prefs)
        except Exception:
            for t in tlist:  # take whatever exists (manual first, then generated)
                transcript = t
                if not t.is_generated:
                    break
        if transcript is None:
            return None
        fetched = transcript.fetch()
        return [
            {"start": s.start, "end": s.start + s.duration, "text": s.text}
            for s in fetched
        ]
    except Exception:
        return None


def http_get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8", errors="replace")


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
        segs.append({"start": start, "end": start + dur, "text": text})
    return segs


VTT_TIME_RE = re.compile(
    r"(?:(\d+):)?(\d{2}):(\d{2})[.,](\d{3})\s*-->\s*(?:(\d+):)?(\d{2}):(\d{2})[.,](\d{3})"
)


def parse_vtt(raw):
    def ts(h, m, s, ms):
        return (int(h or 0)) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000.0

    segs = []
    cur = None
    for line in raw.splitlines():
        line = line.strip()
        m = VTT_TIME_RE.search(line)
        if m:
            if cur and cur["text"]:
                segs.append(cur)
            g = m.groups()
            cur = {"start": ts(*g[:4]), "end": ts(*g[4:]), "text": ""}
        elif cur is not None and line and "-->" not in line and not line.isdigit() \
                and line != "WEBVTT" and not line.startswith(("Kind:", "Language:", "NOTE")):
            clean = re.sub(r"<[^>]+>", "", line).strip()
            if clean:
                cur["text"] = (cur["text"] + " " + clean).strip()
    if cur and cur["text"]:
        segs.append(cur)
    # de-duplicate rolling captions (YouTube auto-subs repeat lines)
    out = []
    for s in segs:
        if out and s["text"] == out[-1]["text"]:
            out[-1]["end"] = s["end"]
        else:
            out.append(s)
    return out


def try_ytdlp_captions(info, lang):
    """Look for subtitles in yt-dlp's info dict (works on many sites)."""
    for source in ("subtitles", "automatic_captions"):
        tracks = info.get(source) or {}
        if not tracks:
            continue
        candidates = []
        if lang and lang != "auto":
            candidates += [k for k in tracks if k == lang or k.startswith(lang + "-")]
        candidates += [k for k in tracks if k == "en" or k.startswith("en-")]
        candidates += [k for k in tracks if k.startswith("en")]
        candidates += list(tracks.keys())
        for key in candidates:
            formats = tracks.get(key) or []
            for want_ext in ("json3", "vtt", "srv3"):
                for f in formats:
                    if f.get("ext") == want_ext and f.get("url"):
                        try:
                            raw = http_get(f["url"])
                            segs = parse_json3(raw) if want_ext in ("json3", "srv3") \
                                else parse_vtt(raw)
                            if segs:
                                return segs, key
                        except Exception:
                            continue
    return None, None


# --------------------------------------------------------------------------
# Whisper fallback (AI transcription of downloaded audio)
# --------------------------------------------------------------------------

def whisper_ready():
    global WHISPER_AVAILABLE
    if WHISPER_AVAILABLE is None:
        try:
            import faster_whisper  # noqa: F401
            WHISPER_AVAILABLE = True
        except Exception:
            WHISPER_AVAILABLE = False
    return WHISPER_AVAILABLE


_MODEL_CACHE = {}
_MODEL_LOCK = threading.Lock()


def get_model(size):
    with _MODEL_LOCK:
        if size not in _MODEL_CACHE:
            from faster_whisper import WhisperModel
            _MODEL_CACHE[size] = WhisperModel(size, device="cpu", compute_type="int8")
        return _MODEL_CACHE[size]


def download_audio(job, url):
    import yt_dlp

    dest = job_path(job, "audio.%(ext)s")

    def hook(d):
        if d["status"] == "downloading":
            total = d.get("total_bytes") or d.get("total_bytes_estimate")
            done = d.get("downloaded_bytes", 0)
            pct = (done / total * 100) if total else 0
            update(job, stage="Downloading audio",
                   percent=round(pct, 1),
                   detail=f"{done / 1048576:.1f} MB downloaded")

    opts = {
        "format": "bestaudio[abr<100]/bestaudio/best",
        "outtmpl": dest,
        "quiet": True,
        "noprogress": True,
        "progress_hooks": [hook],
        "noplaylist": True,
    }
    with yt_dlp.YoutubeDL(opts) as ydl:
        ydl.download([url])
    d = os.path.dirname(dest)
    for f in os.listdir(d):
        if f.startswith("audio."):
            return os.path.join(d, f)
    raise RuntimeError("Audio download failed — no file produced.")


def whisper_transcribe(job, audio_file, lang, model_size):
    model = get_model(model_size)
    update(job, stage="Transcribing with AI", percent=0,
           detail="This runs locally — long videos take a while.")
    kwargs = {"vad_filter": True, "beam_size": 1}
    if lang and lang != "auto":
        kwargs["language"] = lang
    seg_iter, info = model.transcribe(audio_file, **kwargs)
    duration = info.duration or job.get("duration") or 0
    if duration and not job.get("duration"):
        update(job, duration=duration)
    segments = []
    started = time.time()
    for seg in seg_iter:
        segments.append({"start": seg.start, "end": seg.end, "text": seg.text})
        if duration:
            pct = min(seg.end / duration * 100, 99.9)
            elapsed = time.time() - started
            speed = seg.end / elapsed if elapsed > 0 else 0
            remaining = (duration - seg.end) / speed if speed > 0 else 0
            update(job, percent=round(pct, 1), segments_done=len(segments),
                   detail=f"{fmt_ts_clock(seg.end)} of {fmt_ts_clock(duration)} "
                          f"(~{fmt_ts_clock(remaining)} remaining)")
        # checkpoint partial transcript every 200 segments so nothing is lost
        if len(segments) % 200 == 0:
            save_outputs(job, segments)
    return segments


# --------------------------------------------------------------------------
# Job runner
# --------------------------------------------------------------------------

def run_file_job(job, media_path):
    """Transcribe an uploaded audio/video file with Whisper."""
    try:
        lang = job["options"].get("language", "auto")
        model_size = job["options"].get("model", "base")
        if not whisper_ready():
            raise RuntimeError(
                "The AI transcription engine (faster-whisper) is not installed. "
                "Install it with: pip install faster-whisper"
            )
        update(job, status="working", method="whisper",
               stage="Loading AI model", percent=0)
        segments = whisper_transcribe(job, media_path, lang, model_size)
        if not segments:
            raise RuntimeError("No speech detected in this file.")
        update(job, stage="Saving transcript", percent=99.5)
        save_outputs(job, segments)
        update(job, status="done", stage="Done", percent=100,
               segments_done=len(segments), detail="")
    except Exception as e:
        update(job, status="error", stage="Error", error=str(e))


def run_job(job):
    try:
        url = job["url"]
        lang = job["options"].get("language", "auto")
        model_size = job["options"].get("model", "base")

        update(job, status="working", stage="Fetching video info", percent=0)
        import yt_dlp
        with yt_dlp.YoutubeDL({"quiet": True, "noplaylist": True,
                               "skip_download": True}) as ydl:
            info = ydl.extract_info(url, download=False)
        if info.get("_type") == "playlist" and info.get("entries"):
            info = info["entries"][0]
        update(job, duration=info.get("duration"))
        set_job_title(job, info.get("title"))

        # 1) instant path: existing captions
        update(job, stage="Checking for existing captions", percent=5)
        segments = try_youtube_transcript_api(url, lang)
        cap_lang = None
        if not segments:
            segments, cap_lang = try_ytdlp_captions(info, lang)

        if segments:
            update(job, method="captions",
                   detail=f"Found captions ({cap_lang or 'auto'})")
        else:
            # 2) AI fallback
            if not whisper_ready():
                raise RuntimeError(
                    "This video has no captions, and the AI transcription engine "
                    "(faster-whisper) is not installed. Install it with: "
                    "pip install faster-whisper"
                )
            update(job, method="whisper", stage="Downloading audio", percent=0)
            audio_file = download_audio(job, url)
            segments = whisper_transcribe(job, audio_file, lang, model_size)
            try:
                os.remove(audio_file)
            except OSError:
                pass
            if not segments:
                raise RuntimeError("No speech detected in this video.")

        update(job, stage="Saving transcript", percent=99.5)
        save_outputs(job, segments)
        update(job, status="done", stage="Done", percent=100,
               segments_done=len(segments), detail="")
    except Exception as e:
        update(job, status="error", stage="Error", error=str(e))


# --------------------------------------------------------------------------
# Routes
# --------------------------------------------------------------------------

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/transcribe", methods=["POST"])
def api_transcribe():
    data = request.get_json(force=True)
    url = (data.get("url") or "").strip()
    if not re.match(r"^https?://", url):
        return jsonify({"error": "Please paste a valid video link (http/https)."}), 400
    job = new_job(url, {
        "language": data.get("language", "auto"),
        "model": data.get("model", "base"),
    })
    threading.Thread(target=run_job, args=(job,), daemon=True).start()
    return jsonify({"job_id": job["id"]})


ALLOWED_MEDIA = {".mp3", ".wav", ".m4a", ".aac", ".ogg", ".oga", ".opus",
                 ".flac", ".wma", ".mp4", ".mkv", ".webm", ".mov", ".avi",
                 ".m4v", ".3gp", ".amr", ".aiff", ".mp2"}


@app.route("/api/transcribe-file", methods=["POST"])
def api_transcribe_file():
    f = request.files.get("file")
    if not f or not f.filename:
        return jsonify({"error": "No file received."}), 400
    ext = os.path.splitext(f.filename)[1].lower()
    if ext not in ALLOWED_MEDIA:
        return jsonify({"error": f"Unsupported format '{ext}'. Supported: "
                        + ", ".join(sorted(ALLOWED_MEDIA))}), 400
    job = new_job(None, {
        "language": request.form.get("language", "auto"),
        "model": request.form.get("model", "base"),
    }, kind="file")
    set_job_title(job, os.path.splitext(f.filename)[0])
    media_path = job_path(job, "upload" + ext)
    f.save(media_path)
    threading.Thread(target=run_file_job, args=(job, media_path),
                     daemon=True).start()
    return jsonify({"job_id": job["id"]})


@app.route("/api/status/<job_id>")
def api_status(job_id):
    job = JOBS.get(job_id)
    if not job:
        return jsonify({"error": "Unknown job."}), 404
    resp = {k: job[k] for k in ("status", "stage", "percent", "detail", "error",
                                "title", "duration", "method", "segments_done")}
    if job["status"] == "done":
        try:
            with open(job_path(job, "transcript.txt"), encoding="utf-8") as f:
                resp["preview"] = f.read(20000)
        except OSError:
            resp["preview"] = ""
    return jsonify(resp)


FORMATS = {
    "txt":   ("transcript.txt", "txt"),
    "srt":   ("transcript.srt", "srt"),
    "plain": ("transcript_plain.txt", "txt"),
    "md":    ("transcript.md", "md"),
    "docx":  ("transcript.docx", "docx"),
    "pdf":   ("transcript.pdf", "pdf"),
}


@app.route("/api/download/<job_id>/<fmt>")
def api_download(job_id, fmt):
    if fmt not in FORMATS:
        return "Bad format", 400
    job = JOBS.get(job_id)
    if not job:
        return "Unknown job", 404
    name, ext = FORMATS[fmt]
    try:
        if fmt == "docx":
            path = make_docx(job)
        elif fmt == "pdf":
            path = make_pdf(job)
        else:
            path = job_path(job, name)
    except Exception as e:
        return f"Could not generate {fmt}: {e}", 500
    if not os.path.exists(path):
        return "Not ready", 404
    title = sanitize_title(job.get("title")) or "transcript"
    return send_file(path, as_attachment=True, download_name=f"{title}.{ext}")


if __name__ == "__main__":
    print("\n  Video Transcriber running at  http://localhost:5000\n")
    app.run(host="127.0.0.1", port=5000, debug=False, threaded=True)
