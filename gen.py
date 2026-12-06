from PIL import Image, ImageDraw, ImageFont
import math, textwrap
W=H=1024
BG=(244,239,227); INK=(24,28,32); TEAL=(14,46,62); RED=(180,35,24)
GOLD=(214,164,65); PAPER=(255,252,244); MUT=(92,96,98); LINE=(196,188,168)
def F(sz,bold=False,serif=False):
    p="/usr/share/fonts/truetype/dejavu/DejaVu"
    p+= "Serif-Bold.ttf" if serif and bold else "Serif.ttf" if serif else "Sans-Bold.ttf" if bold else "Sans.ttf"
    return ImageFont.truetype(p,sz)
def wrap(d,s,f,mw):
    words=s.split(); lines=[]; cur=""
    for w in words:
        t=(cur+" "+w).strip()
        if d.textlength(t,font=f)<=mw: cur=t
        else:
            if cur: lines.append(cur)
            cur=w
    if cur: lines.append(cur)
    return lines
def txt(d,x,y,s,f,fill=INK,mw=999,lh=None,maxl=9):
    lh=lh or int(f.size*1.18)
    for i,ln in enumerate(wrap(d,s,f,mw)[:maxl]):
        d.text((x,y+i*lh),ln,font=f,fill=fill)
    return y+min(len(wrap(d,s,f,mw)),maxl)*lh
def pill(d,x,y,label,src):
    col={"CONFIRMED":(20,110,70),"REPORTED":(35,85,150),"CLAIM":(185,95,10),"SCHEDULED":(120,55,140)}[label]
    d.rounded_rectangle([x,y,x+92,y+17],8,fill=col)
    d.text((x+46,y+8),label,font=F(9,1),fill=(255,255,255),anchor="mm")
    d.text((x+98,y+8),src,font=F(9),fill=MUT,anchor="lm")
def badge(d,x,y,n,col=RED):
    d.ellipse([x,y,x+30,y+30],fill=col,outline=(255,255,255),width=2)
    d.text((x+15,y+15),str(n),font=F(14,1),fill=(255,255,255),anchor="mm")
HEROES=[
(1,"AFRICA · ELECTION","Gambia votes as Barrow seeks a third term","WHY: 1.15M voters choose by marble among 7 candidates.","CONFIRMED","wires","ballot",(38,110,90)),
(2,"EUROPE · WAR","Russian barrage hits Kyiv and Kaniv overnight","WHY: 123 drones and 25 cruise missiles; 4 killed.","CONFIRMED","wires","barrage",(52,62,92)),
(3,"AMERICAS · MILITARY","Fort Hood execution set for 1pm CST","WHY: Hasan case; first US military execution since 1961.","SCHEDULED","wires","fort",(130,78,42)),
]
CARDS=[
(4,"MIDDLE EAST · AIR","F-16 down near Hormuz","Pilot ejected, rescued by drone boat off Oman; cause disputed.","CLAIM","jet",(70,130,170)),
(5,"ASIA · DISASTER","Fujian tunnel fire kills 26","Truck fire inside tunnel in Fujian.","CONFIRMED","tunnel",(150,60,40)),
(6,"ASIA · ATTACK","Reko Diq mine attacked","5 killed; hostages reported at the mine.","REPORTED","mine",(145,105,55)),
(7,"MARKETS · CRYPTO","Bitcoin below $50k","About $41-45k intraday amid encryption fears.","REPORTED","bitcoin",(35,45,70)),
(8,"EUROPE · ENERGY","Ukraine all-day power cuts","Cuts follow grid strikes.","CONFIRMED","power",(45,55,80)),
(9,"MIDDLE EAST · DIPLOMACY","Doha Forum opens","Iran/US stalemate in focus; Araghchi attends.","REPORTED","forum",(120,90,140)),
(10,"MIDDLE EAST · SHIPPING","Tankers hit off Fujairah","Fire reported near Hormuz shipping lanes.","REPORTED","tanker",(40,110,140)),
(11,"EUROPE · INCIDENT","Sarov explosion: 5 dead","Radiation reported normal after blast.","REPORTED","sarov",(105,105,110)),
(12,"MIDDLE EAST · DEFENCE","Missile downed over Riyadh","Intercepted on the 3rd night.","REPORTED","missile",(70,90,60)),
(13,"MIDDLE EAST · PORT","Farasan pier hit","Limited damage reported at the pier.","REPORTED","pier",(55,125,135)),
]
ALSO=[
(14,"Gambia: 1.15M voters, marble ballots","CONFIRMED"),
(15,"Gambia field: 7 candidates in all","CONFIRMED"),
(16,"Kaniv dam hit claim; traffic closed","CLAIM"),
(17,"Hormuz cause: friendly-fire vs SAM belief","CLAIM"),
(18,"Reko Diq: 950+ people secured","REPORTED"),
(19,"Reko Diq hostages ~24-30, incl. foreigners","REPORTED"),
(20,"Bitcoin: quantum/AI encryption fears","REPORTED"),
(21,"Doha: Iran/US stalemate unresolved","REPORTED"),
(22,"Waltz named White House press secretary","REPORTED"),
(23,"Hezbollah: Qassem protest campaign","REPORTED"),
(24,"Artex hackers claim; China denies link","CLAIM"),
(25,"Bolton: 6 months prison (4 Dec final)","CONFIRMED"),
(26,"US jobs -6,000 in Nov (4 Dec final)","CONFIRMED"),
(27,"Tunisia migrants: 23 dead (4 Dec)","CONFIRMED"),
(28,"Hasan: 2009 Fort Hood attack killed 13","CONFIRMED"),
(29,"Ukraine grid strikes drive the cuts","CONFIRMED"),
]
KPI=[("1.15M","Gambia voters"),("4","Kyiv/Kaniv killed"),("123","drones overnight"),("26","Fujian tunnel dead"),("5 + ~30","Reko Diq toll/hostages"),("1961","last US military execution"),("3rd","night over Riyadh")]
def scene(d,x,y,w,h,kind,base):
    _im=Image.new("RGB",(int(w),int(h)),base); _d=ImageDraw.Draw(_im)
    _scene(_d,0,0,w,h,kind,base); d._image.paste(_im,(int(x),int(y)))
def _scene(d,x,y,w,h,kind,base):
    d.rectangle([x,y,x+w,y+h],fill=base)
    # sky bands + ground for depth
    d.rectangle([x,y+h*0.68,x+w,y+h],fill=tuple(max(0,c-28) for c in base))
    for i in range(5):
        cx=x+18+i*(w-30)/4; d.ellipse([cx-16,y+8+(i%2)*7,cx+16,y+24+(i%2)*7],fill=(255,255,255))
    gy=y+h*0.82
    if kind=="ballot":
        d.rectangle([x+w*0.32,gy-38,x+w*0.68,gy+8],fill=(245,240,220),outline=INK,width=2)
        d.rectangle([x+w*0.42,gy-46,x+w*0.58,gy-38],fill=INK)
        for i,c in enumerate([(220,60,50),(50,140,220),(240,190,50)]):
            d.ellipse([x+w*0.38+i*22,gy-28,x+w*0.38+i*22+16,gy-12],fill=c,outline=(255,255,255))
        for i in range(4):
            px=x+w*0.12+i*w*0.2; d.ellipse([px,gy-34,px+14,gy-20],fill=(245,205,160)); d.rectangle([px+2,gy-20,px+12,gy+8],fill=(35,55,90) if i%2 else (170,55,45))
    elif kind=="barrage":
        for i in range(6):
            bx=x+15+i*w/6; bh=28+(i*13)%34
            d.rectangle([bx,gy-bh,bx+w/9,gy+8],fill=(28,34,52))
            for j in range(3): d.rectangle([bx+4,gy-bh+6+j*10,bx+9,gy-bh+10+j*10],fill=(255,214,110))
        for i in range(4):
            sx=x+30+i*w/4; d.line([sx,y+12,sx+34,gy-42],fill=(255,170,60),width=3); d.ellipse([sx+30,gy-48,sx+42,gy-36],fill=(255,90,40))
    elif kind=="fort":
        d.rectangle([x+w*0.18,gy-34,x+w*0.82,gy+8],fill=(210,185,145),outline=INK,width=2)
        d.polygon([(x+w*0.14,gy-34),(x+w*0.5,gy-58),(x+w*0.86,gy-34)],fill=(120,60,40))
        d.line([x+w*0.5,gy-58,x+w*0.5,gy-78],fill=(255,255,255),width=3)
        d.rectangle([x+w*0.5,gy-78,x+w*0.5+34,gy-64],fill=(180,40,50))
        for i in range(5): d.rectangle([x+w*0.5+i*7,gy-78,x+w*0.5+i*7+3,gy-64],fill=(255,255,255))
        for i in range(6): d.rectangle([x+w*0.24+i*w*0.1,gy-22,x+w*0.24+i*w*0.1+14,gy-6],fill=(70,90,110))
        d.rectangle([x+w*0.47,gy-18,x+w*0.53,gy+8],fill=(90,55,35))
    elif kind=="jet":
        d.polygon([(x+20,gy-25),(x+w*0.55,gy-42),(x+w-25,gy-18),(x+w*0.55,gy-8),(x+35,gy-5)],fill=(230,238,245),outline=INK)
        d.polygon([(x+w*0.45,gy-28),(x+w*0.62,gy-58),(x+w*0.7,gy-24)],fill=(180,40,50))
        d.ellipse([x+w*0.62,gy-34,x+w*0.72,gy-22],fill=(70,160,220))
        d.rectangle([x,y+h-12,x+w,y+h],fill=(30,100,150))
    elif kind=="tunnel":
        d.rectangle([x+12,y+16,x+w-12,gy+10],fill=(90,88,88))
        d.pieslice([x+w*0.22,y+8,x+w*0.78,gy+18],180,360,fill=(25,22,22))
        d.rectangle([x+w*0.22,gy-28,x+w*0.78,gy+10],fill=(25,22,22))
        for i in range(5):
            fx=x+w*0.34+i*18; d.polygon([(fx,gy+4),(fx+8,gy-30-(i%3)*8),(fx+16,gy+4)],fill=(255,120,30) if i%2 else (255,190,50))
    elif kind=="mine":
        d.polygon([(x+8,gy+8),(x+w*0.38,y+18),(x+w*0.62,gy+8)],fill=(165,125,80))
        d.polygon([(x+w*0.45,gy+8),(x+w*0.74,y+28),(x+w-8,gy+8)],fill=(130,95,60))
        d.rectangle([x+w*0.42,gy-24,x+w*0.58,gy+8],fill=(45,35,28))
        d.line([x+w*0.5,gy-24,x+w*0.5,y+16],fill=(255,255,255),width=2)
    elif kind=="bitcoin":
        cx,cy=x+w/2,gy-24; d.ellipse([cx-30,cy-30,cx+30,cy+30],fill=(247,178,40),outline=(255,255,255),width=3)
        d.text((cx,cy),"B",font=F(34,1),fill=(255,255,255),anchor="mm")
        pts=[(x+14,gy-48),(x+w*0.3,gy-38),(x+w*0.48,gy-52),(x+w*0.68,gy-18),(x+w-14,gy-28)]
        d.line(pts,fill=(255,90,80),width=4)
    elif kind=="power":
        for px in (x+w*0.3,x+w*0.72):
            d.line([px,gy+8,px,y+16],fill=(220,225,230),width=4)
            d.line([px-24,y+28,px+24,y+28],fill=(220,225,230),width=3)
            d.line([px-18,gy+8,px,y+34],fill=(180,190,200),width=2); d.line([px+18,gy+8,px,y+34],fill=(180,190,200),width=2)
        d.line([x+w*0.3-24,y+28,x+w*0.72+24,y+28],fill=(255,210,90),width=2)
        d.ellipse([x+w*0.82,y+10,x+w*0.82+24,y+34],fill=(240,240,210))
    elif kind=="forum":
        d.rectangle([x+w*0.18,gy-28,x+w*0.82,gy+8],fill=(238,230,210),outline=INK,width=2)
        d.pieslice([x+w*0.3,y+6,x+w*0.7,gy-6],180,360,fill=(190,160,90))
        for i in range(5): d.rectangle([x+w*0.24+i*w*0.12,gy-24,x+w*0.24+i*w*0.12+8,gy+6],fill=(160,140,110))
    elif kind=="tanker":
        d.rectangle([x,y+h-16,x+w,y+h],fill=(25,95,140))
        d.polygon([(x+16,gy-6),(x+w-16,gy-6),(x+w-36,gy+12),(x+36,gy+12)],fill=(40,45,55))
        for i in range(3): d.rectangle([x+34+i*w*0.22,gy-28,x+34+i*w*0.22+w*0.16,gy-6],fill=(200,90,50))
        d.polygon([(x+w*0.62,gy-28),(x+w*0.68,gy-54),(x+w*0.74,gy-28)],fill=(255,140,40))
    elif kind=="sarov":
        d.rectangle([x+w*0.2,gy-30,x+w*0.8,gy+8],fill=(205,208,210),outline=INK,width=2)
        d.rectangle([x+w*0.62,gy-34,x+w*0.7,gy-24],fill=(170,175,180))
        for i in range(4): d.ellipse([x+w*0.58+i*12,gy-44-(i%2)*3,x+w*0.58+i*12+22,gy-26],fill=(235,235,235))
        d.polygon([(x+w*0.34,gy-28),(x+w*0.42,gy-56),(x+w*0.5,gy-28)],fill=(255,130,40))
    elif kind=="missile":
        for i in range(5):
            bx=x+14+i*w/5; d.rectangle([bx,gy-24-(i%3)*10,bx+w/8,gy+8],fill=(235,225,195))
        d.line([x+18,y+14,x+w*0.62,gy-44],fill=(255,210,90),width=4)
        d.ellipse([x+w*0.6,gy-58,x+w*0.6+28,gy-30],fill=(255,110,45),outline=(255,255,255),width=2)
    elif kind=="pier":
        d.rectangle([x,y+h-18,x+w,y+h],fill=(30,115,145))
        d.rectangle([x+10,gy-8,x+w-10,gy+2],fill=(150,110,70))
        for i in range(5): d.line([x+24+i*w/5,gy+2,x+24+i*w/5,gy+16],fill=(110,80,50),width=4)
        d.rectangle([x+w*0.62,gy-34,x+w*0.82,gy-8],fill=(220,220,215),outline=INK)
        d.polygon([(x+w*0.66,gy-34),(x+w*0.72,gy-56),(x+w*0.78,gy-34)],fill=(255,130,40))
def world_map(d,x,y,w,h):
    d.rounded_rectangle([x,y,x+w,y+h],10,fill=(215,232,238),outline=LINE,width=2)
    d.text((x+12,y+8),"WORLD MAP · pins match story numbers",font=F(12,1),fill=TEAL)
    # stylised continents (relative polygons)
    cont=[[(.03,.32),(.10,.20),(.22,.16),(.30,.24),(.27,.34),(.30,.40),(.22,.44),(.18,.50),(.13,.44),(.07,.42)],
    [(.19,.53),(.27,.51),(.31,.60),(.28,.74),(.23,.86),(.20,.72),(.17,.60)],
    [(.42,.32),(.46,.22),(.54,.20),(.58,.28),(.55,.38),(.48,.40),(.43,.38)],
    [(.43,.45),(.52,.42),(.59,.48),(.58,.60),(.52,.80),(.47,.68),(.42,.56)],
    [(.57,.24),(.72,.15),(.88,.20),(.93,.32),(.85,.44),(.78,.52),(.72,.44),(.65,.50),(.60,.40)],
    [(.77,.60),(.88,.57),(.93,.66),(.86,.74),(.77,.70)]]
    for poly in cont:
        d.polygon([(x+px*w,y+28+py*(h-40)) for px,py in poly],fill=(150,185,140),outline=(95,135,95))
    pins=[(1,.435,.56),(2,.545,.33),(3,.16,.38),(4,.625,.43),(5,.825,.42),(6,.665,.40),(9,.605,.45),(10,.635,.46),(11,.585,.27),(12,.60,.44),(13,.575,.50)]
    for n,px,py in pins:
        cx,cy=x+px*w,y+28+py*(h-40)
        d.ellipse([cx-11,cy-11,cx+11,cy+11],fill=RED,outline=(255,255,255),width=2)
        d.text((cx,cy),str(n),font=F(10,1),fill=(255,255,255),anchor="mm")
    d.text((x+12,y+h-22),"Gambia 1 · Kyiv 2 · Texas 3 · Hormuz 4/10 · Fujian 5",font=F(10),fill=MUT)
def main():
    im=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(im)
    d.rectangle([0,0,W,92],fill=TEAL); d.rectangle([0,92,W,97],fill=GOLD)
    d.text((18,12),"WORLD IN ONE PAGE",font=F(38,1,True),fill=(255,255,255))
    d.text((19,58),"29 stories · 13 pictured · labels show certainty",font=F(13),fill=(205,225,232))
    d.text((1006,10),"Saturday",font=F(30,1,True),fill=GOLD,anchor="ra")
    d.text((1006,46),"5 December 2026",font=F(25,1,True),fill=(255,255,255),anchor="ra")
    d.rectangle([0,97,W,121],fill=RED)
    d.text((512,109),"GAMBIA VOTES  •  KYIV BARRAGE  •  FORT HOOD 1PM CST  •  HORMUZ F-16 CLAIM  •  BITCOIN BELOW $50K",font=F(13,1),fill=(255,255,255),anchor="mm")
    # heroes
    hx=[10,348,686]; hw=[330,330,328]
    for (n,kick,head,why,label,src,kind,col),x,w in zip(HEROES,hx,hw):
        d.rounded_rectangle([x,129,x+w,341],10,fill=PAPER,outline=LINE,width=2)
        scene(d,x+6,135,w-12,88,kind,col); badge(d,x+12,141,n)
        d.text((x+12,228),kick,font=F(10,1),fill=RED)
        yy=txt(d,x+12,242,head,F(18,1),mw=w-24,lh=20,maxl=2)
        txt(d,x+12,yy+1,why,F(11),fill=(55,58,60),mw=w-24,lh=13,maxl=2)
        pill(d,x+12,318,label,src)
    # KPI strip after heroes (geometry variant)
    d.rounded_rectangle([10,349,1014,405],10,fill=(24,38,48))
    for i,(v,lab) in enumerate(KPI):
        cx=10+i*143.4
        if i: d.line([cx,357,cx,397],fill=(80,100,112),width=1)
        d.text((cx+71,358),v,font=F(21,1),fill=GOLD,anchor="ma")
        txt(d,cx+8,384,lab,F(9),fill=(225,235,240),mw=128,lh=10,maxl=2)
        # centre label lines manually via redraw is unnecessary; left in cell is readable
    # cards 5x2
    for idx,(n,kick,head,body,label,kind,col) in enumerate(CARDS):
        r,c=divmod(idx,5); x=10+c*202; y=413+r*122; w=194; h=114
        d.rounded_rectangle([x,y,x+w,y+h],8,fill=PAPER,outline=LINE,width=1)
        scene(d,x+5,y+5,w-10,36,kind,col); badge(d,x+8,y+8,n)
        d.rectangle([x+42,y+10,x+w-8,y+26],fill=(20,28,36))
        d.text((x+46,y+13),kick,font=F(8,1),fill=(255,255,255))
        yy=txt(d,x+9,y+44,head,F(12,1),mw=w-18,lh=14,maxl=2)
        txt(d,x+9,yy+1,body,F(10),fill=(60,63,65),mw=w-18,lh=11,maxl=2)
        pill(d,x+9,y+h-20,label,"wires")
    # bottom: ALSO light left, map right
    d.rounded_rectangle([10,665,566,942],10,fill=(255,248,225),outline=LINE,width=2)
    d.text((22,673),"ALSO TODAY · 14-29",font=F(16,1),fill=TEAL)
    d.text((554,676),"numbered briefs",font=F(10),fill=MUT,anchor="ra")
    for i,(n,s,label) in enumerate(ALSO):
        col=i//8; row=i%8; x=22+col*276; y=700+row*30
        d.ellipse([x,y,x+22,y+22],fill=TEAL); d.text((x+11,y+11),str(n),font=F(10,1),fill=(255,255,255),anchor="mm")
        txt(d,x+27,y-1,s,F(11),mw=238,lh=12,maxl=1)
        d.text((x+27,y+14),label,font=F(7,1),fill=MUT)
    world_map(d,576,665,438,277)
    # footer date check
    d.rectangle([0,950,W,1024],fill=TEAL)
    d.text((16,958),"DATE CHECK",font=F(14,1),fill=GOLD)
    d.text((16,978),"Bolton, US jobs and Tunisia migrants are 4 Dec finals — kept out of today's leads.",font=F(12),fill=(255,255,255))
    d.text((16,996),"Hormuz cause and Kaniv dam are CLAIM, not settled fact. Fort Hood is SCHEDULED for 1pm CST.",font=F(12),fill=(255,255,255))
    d.text((1008,996),"CONFIRMED · REPORTED · CLAIM · SCHEDULED",font=F(10,1),fill=GOLD,anchor="ra")
    im.save("entry.png")
if __name__=="__main__": main()
