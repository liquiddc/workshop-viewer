# Workshop Viewer — notes for Claude

Dan's garage display: this repo is published by GitHub Pages at
https://liquiddc.github.io/workshop-viewer/ and runs on a Lenovo laptop
(ChromeOS Flex) in the garage. `index.html` is the whole app (vosk-browser is
inlined, so the file is ~6 MB — edit only the last `<script>` block and the
HTML/CSS above it; never rewrite the file wholesale).

## Getting jobs onto the viewer
Under redesign (Dec 2026): ntfy.sh relay removed at Dan's request. Next approach being
tested is running the viewer as a Claude artifact with a db that Claude writes jobs into.
Until then, jobs are pasted into the viewer. Never commit job content here — the repo is public.

## Working rule
Confirm the design with Dan before adding any new component or third-party service.
