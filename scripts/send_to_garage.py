#!/usr/bin/env python3
"""Push a job straight to the running Workshop Viewer (no repo storage).

    python3 scripts/send_to_garage.py instructions.md [--dry-run]

The job is gzipped, encrypted with AES-256-GCM and posted to a private
ntfy.sh topic the viewer listens on. Only the ciphertext leaves this machine.

Relay config ("<topic>.<base64url key>") comes from $GARAGE_RELAY or
~/.garage-relay. It is NOT stored in this public repo.
Requires: pip install cryptography
"""
import argparse, base64, gzip, json, os, pathlib, re, secrets, sys, urllib.request

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

HOST = "https://ntfy.sh"
LIMIT = 4000  # ntfy.sh message body limit is 4096 bytes


def b64u_decode(s):
    return base64.urlsafe_b64decode(s + "=" * (-len(s) % 4))


def load_cfg():
    cfg = os.environ.get("GARAGE_RELAY")
    if not cfg:
        p = pathlib.Path.home() / ".garage-relay"
        cfg = p.read_text().strip() if p.exists() else ""
    if "." not in cfg:
        sys.exit("No relay config: set GARAGE_RELAY or write ~/.garage-relay")
    topic, key = cfg.split(".", 1)
    return topic, b64u_decode(key)


def title_of(md):
    m = re.search(r"^\s{0,3}#{1,6}\s+(.+)$", md, re.M)
    first = next((l for l in md.splitlines() if l.strip()), "Untitled")
    return re.sub(r"[#*`]", "", m.group(1) if m else first).strip()[:80]


def seal(md, key):
    payload = json.dumps({"title": title_of(md), "md": md}).encode()
    iv = secrets.token_bytes(12)
    ct = AESGCM(key).encrypt(iv, gzip.compress(payload, 9), None)
    return base64.urlsafe_b64encode(iv + ct).decode().rstrip("=")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("source")
    ap.add_argument("--dry-run", action="store_true", help="print the sealed message, don't send")
    a = ap.parse_args()
    md = pathlib.Path(a.source).read_text().strip() + "\n"
    if not re.search(r"^\s{0,3}\d+[.)]\s", md, re.M):
        sys.exit("No numbered steps found - the viewer pages on numbered steps.")
    topic, key = load_cfg()
    msg = seal(md, key)
    if len(msg) > LIMIT:
        sys.exit(f"Job too big after compression ({len(msg)} > {LIMIT} bytes) - split it into parts.")
    if a.dry_run:
        print(msg)
        return
    req = urllib.request.Request(f"{HOST}/{topic}", data=msg.encode(), method="POST")
    with urllib.request.urlopen(req, timeout=20) as r:
        r.read()
    print(f"sent '{title_of(md)}' ({len(msg)} bytes) to the garage")


if __name__ == "__main__":
    main()
