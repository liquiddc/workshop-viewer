# Workshop Viewer

Single-page instructions viewer for the garage laptop (ChromeOS Flex).

- Paste numbered instructions (Markdown from Claude works best); each step gets its own full screen.
- Offline voice paging via vosk-browser: "page down" / "next", "page up" / "back", "first", "read".
- Keys: Space/arrows/PgUp/PgDn, Home/End, R = read aloud, M = mic, F = fullscreen, Esc = saved jobs.

## Garage inbox
Jobs in `jobs/` (listed in `jobs/index.json`) appear in the viewer's **Garage inbox**, refreshed every 60 s. Add one with `python3 scripts/send_job.py instructions.md`, commit and push; open directly with `?job=<slug>`. See CLAUDE.md for the format.

## Voice model
The first time the mic is used, the page downloads `vosk-model-small-en-us-0.15.tar.gz` (~40 MB) and stores it in the browser; after that it works offline.
It looks for a copy next to `index.html` first, then falls back to
https://ccoreilly.github.io/vosk-browser/models/vosk-model-small-en-us-0.15.tar.gz.
The `Fetch Vosk speech model` GitHub Action downloads that file once and commits it to this repo root, so the app no longer depends on the third-party site. Re-run it from the Actions tab if the model file is ever deleted.
