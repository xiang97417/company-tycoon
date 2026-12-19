import os
from PIL import Image, ImageDraw
os.makedirs('assets', exist_ok=True)
for name, size in [('icon.png',1024),('adaptive-icon.png',1024),('splash.png',1024)]:
    img = Image.new('RGB',(size,size),(16,23,34)); d = ImageDraw.Draw(img); s = size/100
    # office towers + gold coin
    for x,h,c in [(14,46,(44,74,115)),(36,64,(58,94,140)),(60,52,(44,74,115))]:
        d.rectangle([x*s,(88-h)*s,(x+18)*s,88*s], fill=c)
        for wy in range(int(92-h),84,9):
            for wx in range(x+3,x+15,6):
                d.rectangle([wx*s,wy*s,(wx+3)*s,(wy+4)*s], fill=(255,215,106))
    d.ellipse([64*s,8*s,92*s,36*s], fill=(255,215,106), outline=(200,150,30), width=int(2*s))
    d.text((74*s,15*s), "$", fill=(120,85,10))
    img.save('assets/'+name)
print('icons ok')
