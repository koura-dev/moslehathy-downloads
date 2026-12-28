#!/usr/bin/env python3
"""Update ONLY the Sportak cards on the shared dl.koura.top index page.

dl.koura.top is a shared page: other KOURA apps (Moslehathy) live on it too and
are published by a different task. Never regenerate the whole page from here.
This script rewrites just the two Sportak <div class="card"> blocks (size and
SHA-256) and leaves every other byte of index.html untouched.

    python3 update_sportak.py
"""
import hashlib
import os
import re
import sys

PAGE = "index.html"

APPS = {
    "sportak-captain.apk": "سبورتاك كابتن",
    "sportak-client.apk": "سبورتاك",
}


def human(n):
    return f"{n / (1024 * 1024):.1f} ميجابايت"


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    if not os.path.exists(PAGE):
        sys.exit("index.html not found")

    html = open(PAGE, encoding="utf-8").read()
    original = html
    changed = []

    for apk, title in APPS.items():
        if not os.path.exists(apk):
            print(f"skip {apk}: not in this directory")
            continue

        size = human(os.path.getsize(apk))
        digest = sha256(apk)

        # Find the card block that links to this APK and patch only its numbers.
        pattern = re.compile(
            r'(<div class="card">(?:(?!</div>\s*<div class="card">|</div>\s*</div>).)*?href="'
            + re.escape(apk)
            + r'"(?:(?!</div>\s*<div class="card">|</div>\s*</div>).)*?</div>)',
            re.S,
        )
        match = pattern.search(html)
        if not match:
            print(f"warn {apk}: card not found, add it by hand")
            continue

        card = match.group(1)
        patched = re.sub(r"نزّل التطبيق \([^)]*\)", f"نزّل التطبيق ({size})", card)
        patched = re.sub(r'(<dt>الحجم</dt><dd>)[^<]*(</dd>)', rf"\g<1>{size}\g<2>", patched)
        patched = re.sub(r'(<dd class="hash" dir="ltr">)[^<]*(</dd>)', rf"\g<1>{digest}\g<2>", patched)

        if patched != card:
            html = html.replace(card, patched)
            changed.append(apk)

    if html != original:
        open(PAGE, "w", encoding="utf-8").write(html)
        print("updated:", ", ".join(changed))
    else:
        print("nothing to change (sizes and hashes already current)")


if __name__ == "__main__":
    main()
