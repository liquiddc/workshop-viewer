# Workshop Viewer — notes for Claude

Dan's garage display: this repo is published by GitHub Pages at
https://liquiddc.github.io/workshop-viewer/ and runs on a Lenovo laptop
(ChromeOS Flex) in the garage. `index.html` is the whole app (vosk-browser is
inlined, so the file is ~6 MB — edit only the last `<script>` block and the
HTML/CSS above it; never rewrite the file wholesale).

## Getting jobs onto the viewer
Jobs live in the PRIVATE repo `liquiddc/workshop-jobs`, folder `jobs/`, never in this public repo.
The viewer polls that folder every 20 s via the GitHub API using a read-only fine-grained
token stored only in the Lenovo's browser (Jobs repo setup, bottom of the home screen).
To send a job, follow `CLAUDE.md` in workshop-jobs: write `jobs/YYYY-MM-DD-<slug>.md` and push.
A new job opens itself if the viewer is on its home screen; mid-job it shows a banner (N opens).
Deleting the file from the repo removes it from the viewer.

## Working rule
Confirm the design with Dan before adding any new component or third-party service.
