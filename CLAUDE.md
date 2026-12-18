# Workshop Viewer — notes for Claude

Dan's garage display: this repo is published by GitHub Pages at
https://liquiddc.github.io/workshop-viewer/ and runs on a Lenovo laptop
(ChromeOS Flex) in the garage. `index.html` is the whole app (vosk-browser is
inlined, so the file is ~6 MB — edit only the last `<script>` block and the
HTML/CSS above it; never rewrite the file wholesale).

## "Send this to the garage"
Jobs are NOT stored in this repo. They are pushed straight to the running
viewer, encrypted, over ntfy.sh (the viewer holds an EventSource open to a
private topic; ntfy.sh caches messages ~12 h, so a sleeping laptop catches up).

When Dan asks to send instructions to the garage / the Lenovo / the workshop viewer:

1. Write the instructions as Markdown in the garage format:
   - `# Title` first line (becomes the job name).
   - `## Tools & parts` section first (bullets).
   - Numbered steps (`1.`, `2.` …), one action per step, short enough to read at 1.5 m.
     The viewer gives each numbered step its own screen; prose without numbers is one giant page.
   - Torques, measurements and part numbers in **bold**.
   - Safety warnings as their own line starting `Warning:` immediately before the step they apply to.
   - Extra `##` headings split sections (e.g. `## Bleed`); numbering may restart per section.
2. Get the relay config (`<topic>.<key>`) from the Shaftesbury St House project doc
   `claude/garage-relay.md` (never commit it here), then:
   `pip install cryptography` and
   `GARAGE_RELAY='<topic>.<key>' python3 scripts/send_to_garage.py /tmp/job.md`
3. The session's network must allow `ntfy.sh`. If the POST is refused, tell Dan
   the host needs allowing in claude.ai Settings > Capabilities.
4. Tell Dan it's sent. If the viewer is on its home screen the job opens itself;
   mid-job it shows a yellow "New job" banner (click or press N).

Limit: ~4 KB after compression (a long job); split bigger jobs into Part 1 / Part 2.
Do not commit job content to this repo — it is public.
