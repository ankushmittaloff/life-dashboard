"""Publish the three daily wallpapers using the master HTML as source of truth."""
import base64
import json
import os
import shutil
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / '_site'
WALL = SITE / 'wallpapers'
WALL.mkdir(parents=True, exist_ok=True)
shutil.copy2(ROOT / 'index.html', SITE / 'index.html')
(SITE / '.nojekyll').touch()
with sync_playwright() as p:
    opts = {'headless': True, 'args': ['--no-sandbox']}
    if os.environ.get('CHROMIUM_EXECUTABLE'):
        opts['executable_path'] = os.environ['CHROMIUM_EXECUTABLE']
    browser = p.chromium.launch(**opts)
    page = browser.new_page(viewport={'width': 1440, 'height': 900})
    # No web server, file URL or outside network is needed to render the HTML.
    page.set_content((ROOT / 'index.html').read_text(encoding='utf-8'), wait_until='load')
    page.wait_for_function('window.lifeDashboard && document.querySelector("#scene svg")')
    config = page.evaluate('lifeDashboard.config')
    # Capture one date for all three exports, even if midnight occurs during build.
    today = page.evaluate('lifeDashboard.getState().today.toISOString().slice(0,10)')
    for kind in ('mac', 'desktop', 'phone'):
        data = page.evaluate('([k,d]) => lifeDashboard.wallpaperPNG(k, lifeDashboard.getState(lifeDashboard.parseDate(d)))', [kind, today])
        (WALL / f'{kind}.png').write_bytes(base64.b64decode(data.split(',', 1)[1]))
    (WALL / 'status.json').write_text(json.dumps({'date': today, 'timezone': config['timezone'], 'sizes': config['wallpaper']}, indent=2), encoding='utf-8')
    browser.close()
print(f'Published dashboard and three wallpapers for {today}')
