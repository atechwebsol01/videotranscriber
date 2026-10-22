"""
Command-line video transcriber.

Usage:
    python transcribe.py <video-url-or-media-file> [options]

Examples:
    python transcribe.py https://www.youtube.com/watch?v=XXXX
    python transcribe.py https://youtu.be/XXXX --lang en
    python transcribe.py lecture.mp3 --model small
    python transcribe.py https://youtu.be/XXXX --out C:\\transcripts

Options:
    --lang  <code>   preferred language (default: auto)
    --model <size>   whisper model if no captions: tiny | base | small (default: base)
    --out   <dir>    where to copy the transcript files (default: current folder)
"""

import argparse
import os
import shutil
import sys
import threading
import time

import app  # reuse the web app's transcription engine


def main():
    p = argparse.ArgumentParser(description="Transcribe a video link or media file.")
    p.add_argument("source", help="video URL (YouTube etc.) or path to an audio/video file")
    p.add_argument("--lang", default="auto", help="preferred language code (default auto)")
    p.add_argument("--model", default="base", choices=["tiny", "base", "small", "medium"],
                   help="whisper model when AI transcription is needed")
    p.add_argument("--out", default=".", help="output directory for transcript files")
    p.add_argument("--format", default="md,txt",
                   help="comma-separated: md, txt, srt, plain, docx, pdf, or 'all' "
                        "(default: md,txt)")
    args = p.parse_args()

    valid = ["md", "txt", "srt", "plain", "docx", "pdf"]
    if args.format.strip().lower() == "all":
        formats = valid
    else:
        formats = [f.strip().lower() for f in args.format.split(",") if f.strip()]
        bad = [f for f in formats if f not in valid]
        if bad:
            p.error(f"unknown format(s): {', '.join(bad)}. "
                    f"Choose from: {', '.join(valid)}, all")

    options = {"language": args.lang, "model": args.model}

    if os.path.isfile(args.source):
        job = app.new_job(None, options, kind="file")
        job["title"] = os.path.basename(args.source)
        worker = threading.Thread(target=app.run_file_job,
                                  args=(job, os.path.abspath(args.source)), daemon=True)
    else:
        job = app.new_job(args.source, options)
        worker = threading.Thread(target=app.run_job, args=(job,), daemon=True)

    worker.start()
    last_line = ""
    while job["status"] not in ("done", "error"):
        line = f"\r{job['stage']}  {job['percent']}%  {job['detail']}".ljust(len(last_line))
        sys.stdout.write(line)
        sys.stdout.flush()
        last_line = line
        time.sleep(0.5)
    sys.stdout.write("\r" + " " * len(last_line) + "\r")

    if job["status"] == "error":
        print(f"ERROR: {job['error']}")
        sys.exit(1)

    title = job.get("title") or "transcript"
    safe = app.sanitize_title(title) or "transcript"
    os.makedirs(args.out, exist_ok=True)
    copied = []
    for fmt in formats:
        if fmt == "docx":
            src, suffix = app.make_docx(job), ".docx"
        elif fmt == "pdf":
            print("Generating PDF…")
            src, suffix = app.make_pdf(job), ".pdf"
        else:
            name, ext = app.FORMATS[fmt]
            src = app.job_path(job, name)
            suffix = " (plain).txt" if fmt == "plain" else "." + ext
        dst = os.path.join(args.out, safe + suffix)
        shutil.copyfile(src, dst)
        copied.append(dst)

    dur = job.get("duration")
    print(f"Done!  {title}")
    if dur:
        h, rem = divmod(int(dur), 3600)
        m, s = divmod(rem, 60)
        print(f"Video length: {h}h {m}m {s}s   |   method: {job['method']}   "
              f"|   segments: {job['segments_done']}")
    print("Saved:")
    for c in copied:
        print(f"  {c}")


if __name__ == "__main__":
    main()
