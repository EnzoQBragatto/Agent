"""Captura os documentos locais da execução; não simula a interface do harness."""
from pathlib import Path
from playwright.sync_api import sync_playwright

root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(channel='msedge',headless=True)
    page=browser.new_page(viewport={'width':1400,'height':1000},device_scale_factor=1)
    for source in sorted((root/'evidencias').glob('*.html')):
        page.goto(source.as_uri(),wait_until='load')
        page.screenshot(path=str(source.with_suffix('.png')),full_page=True)
    browser.close()
print('Quatro capturas de registros concluídas.')
