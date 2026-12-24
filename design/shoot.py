import sys
from designs import D
try:
    import designs2; D.update(designs2.D)
except ImportError: pass
from playwright.sync_api import sync_playwright
ids=sys.argv[1:] or list(D)
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1080,'height':1080})
    for k in ids:
        open('t.html','w').write(D[k]); g.goto('file:///home/claude/design/t.html'); g.evaluate('document.fonts.ready'); g.wait_for_timeout(150); g.screenshot(path=f'out/{k}.jpg',type='jpeg',quality=93)
    b.close()
from PIL import Image
n=len(ids);c=min(4,n);S=500;G=Image.new('RGB',(c*S,-(-n//c)*S))
for i,k in enumerate(ids):G.paste(Image.open(f'out/{k}.jpg').resize((S-6,S-6),3),((i%c)*S,(i//c)*S))
G.save('/tmp/sheet.jpg',quality=88)
