# 🎥 Video Transcriber

Transcribe videos of **any length** (20+ hours) from just a link — no upload needed.
Also transcribes uploaded **audio/video files** in any common format.

There are two versions:

| | Desktop app (this folder) | Web app (Vercel) |
|---|---|---|
| URL | http://localhost:5000 | https://video-transcriber-pied.vercel.app |
| YouTube links | ✅ always works | ⚠️ needs a proxy (see below) |
| Other video sites | ✅ (1000+ sites via yt-dlp) | ❌ |
| Videos **without** captions | ✅ AI transcribes locally | ❌ |
| Audio/video file upload | ✅ MP3, WAV, M4A, OGG, FLAC, MP4, MKV… | ❌ |
| Max length | Unlimited (tested 8h40m instantly) | Unlimited (captions only) |

## Desktop app

Double-click **`Start Transcriber.bat`** — it opens http://localhost:5000 in your browser.

How it works:
1. Paste any video link → it first looks for existing captions (**instant**, even for a
   20-hour video).
2. If the video has no captions, it downloads only the audio and transcribes it with a
   local AI (faster-whisper). Progress and time-remaining are shown live, and partial
   transcripts are saved every 200 segments so nothing is ever lost.
3. Or switch to the **Audio / video file** tab and drop in any media file.

Downloads: **Markdown, TXT (timestamped), Word (.docx), PDF, SRT subtitles, plain
text**. Transcripts are also kept in the `jobs/` folder — each job gets a readable
folder name like `2026-07-11 17.26 - Learn JavaScript - Full Course for Beginners`.

First AI transcription downloads the model (~74 MB for "base") automatically.

## CLI

```
python transcribe.py <link-or-file> [--format md,txt] [--lang auto] [--model base] [--out DIR]
```

`--format` takes any combination of `md, txt, srt, plain, docx, pdf` or `all`
(default: `md,txt`). Examples:

```
python transcribe.py "https://youtu.be/VIDEO_ID"
python transcribe.py "https://youtu.be/VIDEO_ID" --format all --out C:\transcripts
python transcribe.py "https://youtu.be/VIDEO_ID" --format pdf,docx
python transcribe.py recording.mp3 --model small --format md
```

## Web app (Vercel)

Deployed from the `web/` folder. Beautiful single-page UI + a Python serverless
function that fetches YouTube captions.

**Important:** YouTube blocks requests coming from cloud/datacenter IPs (Vercel, AWS,
etc.) — this affects *every* transcript website, not just ours. The function already
tries 3 fallback routes, but for reliable operation you need a rotating **residential
proxy**. Cheapest good option is [Webshare](https://www.webshare.io/) (~$3/month,
"Residential" plan — NOT "Proxy Server"):

1. Sign up at webshare.io and buy a small residential plan.
2. Copy your proxy username & password from the dashboard.
3. Add them to Vercel:
   ```
   cd web
   vercel env add WEBSHARE_USER production
   vercel env add WEBSHARE_PASS production
   vercel deploy --prod --yes
   ```
4. Done — the site will then work reliably for everyone, any video length.

To redeploy after changes: `cd web` then `vercel deploy --prod --yes`.

## Files

- `app.py` — desktop app (Flask, port 5000)
- `templates/index.html` — desktop UI
- `web/` — Vercel deployment (static UI + `api/transcribe.py` serverless function)
- `jobs/` — saved transcripts (one folder per job)
