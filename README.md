# Workshop Viewer

Single-page instructions viewer for the garage laptop (ChromeOS Flex).

- Jobs arrive by direct send (below) or can be pasted; each numbered step gets its own full screen.
- Offline voice paging via vosk-browser: "page down" / "next", "page up" / "back", "first", "read".
- Keys: Space/arrows/PgUp/PgDn, Home/End, R = read aloud, M = mic, F = fullscreen, Esc = saved jobs.

## Direct send
Jobs are pushed straight to the running viewer, AES-256-GCM encrypted, via an
ntfy.sh topic (`scripts/send_to_garage.py`). Nothing is stored in this repo.
Set up a device once by opening the app with `#relay=<topic>.<key>` in the URL;
the fragment never leaves the browser and is removed after it is saved.

## Voice model
The first time the mic is used, the page downloads `vosk-model-small-en-us-0.15.tar.gz` (~40 MB) and stores it in the browser; after that it works offline.
It looks for a copy next to `index.html` first, then falls back to
https://ccoreilly.github.io/vosk-browser/models/vosk-model-small-en-us-0.15.tar.gz.
The `Fetch Vosk speech model` GitHub Action downloads that file once and commits it to this repo root, so the app no longer depends on the third-party site. Re-run it from the Actions tab if the model file is ever deleted.
