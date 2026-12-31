"""Build the double-clickable offline clock or the Vercel site."""
import argparse
import json
from pathlib import Path

import clock

ROOT = Path(__file__).resolve().parent


def build(output):
    template = (ROOT / "index.html").read_text(encoding="utf-8")
    motion = (ROOT / "motion.js").read_text(encoding="utf-8")
    source = (ROOT / "clock.py").read_text(encoding="utf-8")
    assets = json.dumps([source, clock.parts], separators=(",", ":"))
    # Escape markup in embedded text so it cannot close the script element.
    assets = assets.replace("<", r"\u003c")
    tag = '<script src="/motion.js"></script>'
    if template.count(tag) != 1:
        raise ValueError("Expected a single motion.js script tag in index.html")
    embedded = f'<script id="clock-data" type="application/json">{assets}</script>'
    html = template.replace(tag, embedded + "\n<script>\n" + motion + "\n</script>")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(html, encoding="utf-8")
    print(f"Built {output}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site", action="store_true", help="Write dist/index.html")
    args = parser.parse_args()
    build(ROOT / ("dist/index.html" if args.site else "Start.html"))
