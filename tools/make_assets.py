#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, deterministic)."""
from PIL import Image, ImageDraw, ImageFont
def _font(sz,bold=True):
    try:
        return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf"%("-Bold" if bold else ""),sz)
    except Exception:
        return ImageFont.load_default()
ACCENT="#ef4444"; ACCENT2="#f97316"; HERO="calendar"
def hx(c): return tuple(int(c[i:i+2],16) for i in (1,3,5))
def frame(shift=0):
    im=Image.new("RGB",(1200,675),(10,10,15)); d=ImageDraw.Draw(im,"RGBA")
    for y in range(675):
        d.line([(0,y),(1200,y)],fill=(10+ y//28,10+y//34,15+y//20))
    d.rounded_rectangle([48,44,258,92],24,fill=hx(ACCENT))
    d.text((72,54),"ARA 1414",fill=(17,17,17),font=_font(30))
    d.text((52,116),"Mars Weather Notebook",fill=(244,244,245),font=_font(33))
    d.text((52,168),"sol calendar · seasons · weather log",fill=(212,212,216),font=_font(24,False))
    d.text((52,522),"MSD 54,000+",fill=hx(ACCENT),font=_font(56))
    d.text((52,596),"127.0.0.1:14140 - EN / PT / ES - local-first",fill=(161,161,170),font=_font(22,False))
    if HERO=="calendar":
        for i in range(28):
            x=560+(i%7)*82; y=120+(i//7)*96
            hot=(i+shift)%7==3
            d.rounded_rectangle([x,y,x+68,y+80],16,fill=hx(ACCENT) if hot else (60,18,18),outline=hx(ACCENT))
            d.text((x+22,y+26),str(i+1),fill=(17,17,17) if hot else (254,226,226),font=_font(26))
    elif HERO=="moon":
        d.ellipse([620,90,1080,550],fill=(214,211,209))
        d.ellipse([720,180,820,280],fill=(168,162,158)); d.ellipse([880,330,1000,450],fill=(168,162,158))
        for i,(x,y) in enumerate([(760,240),(850,320),(700,380),(930,220),(820,440),(980,390)]):
            r=13+((i+shift)%3)*3
            d.ellipse([x-r,y-r,x+r,y+r],fill=(17,17,17),outline=(251,191,36),width=5)
    elif HERO=="ribbons":
        import math
        for k in range(6):
            pts=[(520+x,150+k*62+int(38*math.sin((x+shift*28)/130+k))) for x in range(0,640,16)]
            d.line(pts,fill=hx(ACCENT) if k%2==0 else hx(ACCENT2),width=13-k)
    else:
        import math
        for k in range(5):
            pts=[(560+x,90+k*44+int(70*math.sin((x+shift*30)/150+k*0.9))) for x in range(0,620,14)]
            d.polygon(pts+[(1180,40),(560,40)],fill=hx(ACCENT)+(90-k*12,))
        for i in range(40):
            x=(i*97+shift*7)%1150+20; y=(i*61)%420+40
            d.ellipse([x,y,x+3,y+3],fill=(255,255,255))
    return im
if __name__=="__main__":
    frame(0).save("assets/print.png")
    frames=[frame(s) for s in range(12)]
    frames[0].save("assets/demo.gif",save_all=True,append_images=frames[1:],duration=180,loop=0)
    print("assets/print.png assets/demo.gif")
