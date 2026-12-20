"""Export documentation artwork from assets/source with local fonts and Edge.

From the repository root on Windows (Segoe UI, Consolas, Microsoft Edge):
    python -m pip install playwright==1.66.0 Pillow==13.0.0
    python tools/render.py
    python tools/render.py --check

Uses the installed browser offline. Edit SVG text and paths directly. Each source
mirrors its output path below assets. The console inset uses the gallery original.
"""
import argparse
import io
import xml.etree.ElementTree as ET
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

ASSETS = Path(__file__).resolve().parents[1] / "assets"
SOURCE = ASSETS / "source"


def render(page, src):
    svg = src.read_text(encoding="utf-8")
    # Resize the local inset once with a fixed filter. Browser resampling may
    # vary between renders, even in the same browser build.
    inset = ET.fromstring(svg).find("{http://www.w3.org/2000/svg}image")
    if inset is not None:
        original = ASSETS / "screenshots" / "recursive-run-evidence.webp"
        if (src.parent / inset.get("href")).resolve() != original:
            raise ValueError(f"Unexpected inset in {src.name}")
        svg = svg.replace(inset.get("href"), "")
    page.set_content("<style>body{margin:0}svg{display:block}</style>" + svg)
    page.evaluate("document.fonts.ready")
    issues = page.evaluate("""() => {
      const errors = [], bounds = document.querySelector("svg").viewBox.baseVal;
      const labels = Array.from(document.querySelectorAll("text"));
      const boxes = labels.map(label => label.getBBox());
      boxes.forEach((b,i) => {
        if (b.x < 12 || b.x+b.width > bounds.width-12 ||
            b.y < 4 || b.y+b.height > bounds.height-4)
          errors.push(labels[i].textContent + " outside margins");
        for (let j=0; j<i; j++) {
          const a = boxes[j];
          if (a.x < b.x+b.width && b.x < a.x+a.width &&
              a.y+2 < b.y+b.height && b.y+2 < a.y+a.height)
            errors.push(labels[i].textContent + " overlaps " + labels[j].textContent);
        }
      });
      return errors;
    }""")
    if issues:
        raise ValueError(f"{src.name}: {issues}")
    raster = page.locator("svg").screenshot()
    out = io.BytesIO()
    with Image.open(io.BytesIO(raster)) as image:
        frame = image.convert("RGB")
        if inset is not None:
            x, y, width, height = (
                2 * int(inset.get(attr)) for attr in ("x", "y", "width", "height")
            )
            with Image.open(original) as view:
                view.thumbnail((width, height), Image.Resampling.LANCZOS)
                frame.paste(view, (x, y))
        else:
            # Index flat vector colors only. Preserve the Console inset in RGB.
            frame = frame.quantize(colors=256, dither=Image.Dither.NONE)
        frame.save(out, format="PNG", optimize=True)
    return out.getvalue()


def main():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--check", action="store_true", help="compare without writing")
    check = args.parse_args().check
    errors = []
    with sync_playwright() as api:
        browser = api.chromium.launch(channel="msedge", headless=True)
        page = browser.new_page(device_scale_factor=2, offline=True, java_script_enabled=False)
        for src in sorted(SOURCE.rglob("*.svg")):
            dest = ASSETS / src.relative_to(SOURCE).with_suffix(".png")
            try:
                data = render(page, src)
            except ValueError as error:
                errors.append(str(error))
                continue
            if check:
                if not dest.exists() or dest.read_bytes() != data:
                    errors.append(f"Export differs: {dest.name}")
            else:
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(data)
            print(dest.relative_to(ASSETS), len(data))
        browser.close()
    if errors:
        raise SystemExit("\n".join(errors))


if __name__ == "__main__":
    main()
