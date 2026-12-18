#!/usr/bin/env python3
"""Add or update a job in the garage inbox.

    python3 scripts/send_job.py path/to/instructions.md [--slug my-job]
    python3 scripts/send_job.py --remove my-job
    python3 scripts/send_job.py --list

Writes jobs/<slug>.md and rebuilds jobs/index.json (newest first).
Title comes from the first Markdown heading. Re-sending the same slug
updates the job; the viewer shows it as NEW and restarts at step 1.
"""
import argparse, datetime, hashlib, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
JOBS = ROOT / "jobs"
INDEX = JOBS / "index.json"
MAX_JOBS = 30


def slugify(text):
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return s[:60] or "job"


def title_of(md):
    m = re.search(r"^\s{0,3}#{1,6}\s+(.+)$", md, re.M)
    first = next((l for l in md.splitlines() if l.strip()), "Untitled")
    return re.sub(r"[#*`]", "", m.group(1) if m else first).strip()[:80]


def load_index():
    try:
        return json.loads(INDEX.read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_index(items):
    items = [i for i in items if (JOBS / i["file"]).exists()]
    items.sort(key=lambda i: i.get("sent", ""), reverse=True)
    INDEX.write_text(json.dumps(items[:MAX_JOBS], indent=2) + "\n")
    return items


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("source", nargs="?")
    ap.add_argument("--slug")
    ap.add_argument("--remove")
    ap.add_argument("--list", action="store_true")
    a = ap.parse_args()
    JOBS.mkdir(exist_ok=True)
    items = load_index()

    if a.list:
        for i in items:
            print(f'{i["slug"]:40} {i["sent"]}  {i["title"]}')
        return
    if a.remove:
        f = JOBS / f"{a.remove}.md"
        if f.exists():
            f.unlink()
        save_index([i for i in items if i["slug"] != a.remove])
        print("removed", a.remove)
        return
    if not a.source:
        ap.error("give a Markdown file, --remove SLUG or --list")

    md = pathlib.Path(a.source).read_text().strip() + "\n"
    if not re.search(r"^\s{0,3}\d+[.)]\s", md, re.M):
        sys.exit("No numbered steps found - the viewer pages on numbered steps.")
    title = title_of(md)
    slug = a.slug or slugify(title)
    (JOBS / f"{slug}.md").write_text(md)
    entry = {
        "slug": slug,
        "file": f"{slug}.md",
        "title": title,
        "rev": hashlib.sha1(md.encode()).hexdigest()[:10],
        "sent": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
    }
    save_index([i for i in items if i["slug"] != slug] + [entry])
    print(f"queued {slug}: https://liquiddc.github.io/workshop-viewer/?job={slug}")


if __name__ == "__main__":
    main()
