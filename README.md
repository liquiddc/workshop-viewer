# Workshop Viewer

Single-page instructions viewer for the garage laptop (ChromeOS Flex).

- Jobs arrive from the private `liquiddc/workshop-jobs` repo (`jobs/*.md`, polled every 20 s with a read-only token kept in the browser), or can be pasted. Each numbered step gets its own full screen.
- Offline voice paging via vosk-browser: "page down" / "next", "page up" / "back", "first", "read", "job list" / "home" (back to the job list).
- Keys: arrows/PgUp/PgDn/Enter = page, Home/End, Space or M = voice on/off, R = read aloud, F = fullscreen, Esc = saved jobs.

## Voice model
The first time the mic is used, the page downloads `vosk-model-small-en-us-0.15.tar.gz` (~40 MB) and stores it in the browser; after that it works offline.
It looks for a copy next to `index.html` first, then falls back to
https://ccoreilly.github.io/vosk-browser/models/vosk-model-small-en-us-0.15.tar.gz.
The `Fetch Vosk speech model` GitHub Action downloads that file once and commits it to this repo root, so the app no longer depends on the third-party site. Re-run it from the Actions tab if the model file is ever deleted.
