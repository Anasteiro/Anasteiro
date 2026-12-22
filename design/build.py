"""Build the README images in assets/ from design/plates.html.

    pip install playwright pillow && playwright install chromium
    python design/build.py
"""
import io
import os
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "assets"

with sync_playwright() as p:
    # CHROMIUM can point at a browser that is already installed.
    browser = p.chromium.launch(executable_path=os.environ.get("CHROMIUM"))
    page = browser.new_page(viewport={"width": 960, "height": 900}, device_scale_factor=2)
    page.set_default_timeout(10000)
    page.on("pageerror", lambda e: print("page error:", e))
    page.goto((HERE / "plates.html").as_uri())
    page.wait_for_selector("body[data-ready]")
    for plate in page.locator(".plate").all():
        name = plate.get_attribute("id")
        shot = Image.open(io.BytesIO(plate.screenshot())).convert("RGB")
        # Flat figures stay lossless; the watercolor does not need to be.
        options = {"quality": 90} if name.startswith("hero") else {"lossless": True}
        shot.save(OUT / f"{name}.webp", method=6, **options)
        print(name, shot.size, (OUT / f"{name}.webp").stat().st_size // 1024, "KB")
    for divider in page.locator(".divider").all():
        svg = divider.evaluate("e => new XMLSerializer().serializeToString(e)")
        path = OUT / f"{divider.get_attribute('id')}.svg"
        path.write_text(svg + "\n", encoding="utf-8")
        print(path.name, path.stat().st_size // 1024, "KB")
    browser.close()
