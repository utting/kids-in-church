import math,os
from playwright.sync_api import sync_playwright
pts="L".join(f"{96+(58 if i%2==0 else 23)*math.sin(i*math.pi/8):.1f} {88-(58 if i%2==0 else 23)*math.cos(i*math.pi/8):.1f}" for i in range(16))
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 192 192" width="192" height="192"><rect width="192" height="192" rx="40" fill="#1c2d6e"/><path d="M{pts}Z" fill="#ffe14d" stroke="#fff8c9" stroke-width="4"/><circle cx="84" cy="84" r="6" fill="#2b1d14"/><circle cx="108" cy="84" r="6" fill="#2b1d14"/><path d="M82 98Q96 114 110 98" stroke="#9a6b00" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M50 160H142L130 178H62Z" fill="#c48a50"/><path d="M56 158l80 -6M66 152l60 10" stroke="#f0cb62" stroke-width="6"/></svg>'
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':192,'height':192})
    g.set_content('<body style="margin:0">'+svg); os.makedirs('res/mipmap-xxxhdpi',exist_ok=True)
    g.screenshot(path='res/mipmap-xxxhdpi/icon.png',omit_background=True); b.close()
