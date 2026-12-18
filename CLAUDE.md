# Workshop Viewer — notes for Claude

Dan's garage display: this repo is published by GitHub Pages at
https://liquiddc.github.io/workshop-viewer/ and runs on a Lenovo laptop
(ChromeOS Flex) in the garage. `index.html` is the whole app (vosk-browser is
inlined, so the file is ~6 MB — edit only the last `<script>` block and the
HTML/CSS above it; never rewrite the file wholesale).

## "Send this to the garage"
When Dan asks to send instructions to the garage / the Lenovo / the workshop viewer:

1. Write the instructions as Markdown in the garage format:
   - `# Title` first line (becomes the job name).
   - `## Tools & parts` section first (bullets).
   - Numbered steps (`1.`, `2.` …), one action per step, short enough to read at 1.5 m.
     The viewer gives each numbered step its own screen; prose without numbers is one giant page.
   - Torques, measurements and part numbers in **bold**.
   - Safety warnings as their own line starting `Warning:` immediately before the step they apply to.
   - Extra `##` headings split sections (e.g. `## Bleed`); numbering may restart per section.
2. Save it to a temp file and run `python3 scripts/send_job.py /tmp/job.md`
   (re-sending the same title/slug updates the job).
3. Commit only `jobs/` with a message like `Garage job: <title>` and push to `main`.
4. Tell Dan it's sent and give the direct link it printed
   (`https://liquiddc.github.io/workshop-viewer/?job=<slug>`). Pages takes ~1 minute;
   the viewer's inbox refreshes every 60 s or on ↻.

The repo is public: never send anything private (addresses, account numbers, client data).
Housekeeping: `python3 scripts/send_job.py --list` / `--remove <slug>`; the index keeps the newest 30.
