#!/usr/bin/env python3
"""Render entry.png: golden retriever pretending innocence amid exploded cushion.
Editorial-cartoon PIL illustration, supersampled 2x then downscaled."""
import math, random
from PIL import Image, ImageDraw, ImageFilter

S = 2  # supersample
W = 1024 * S
random.seed(42)

INK = (74, 44, 28)
WALL = (250, 232, 200)
WALL2 = (244, 214, 170)
FLOOR = (176, 116, 72)
FLOOR2 = (155, 98, 58)
SOFA = (38, 128, 128)
SOFA_D = (27, 99, 103)
SOFA_L = (66, 155, 150)
CUSH = (232, 122, 82)      # torn cushion: warm coral, pops vs teal
CUSH_D = (198, 92, 60)
FLUFF = (255, 252, 244)
FLUFF_SH = (232, 222, 205)
GOLD = (232, 168, 84)
GOLD_L = (246, 196, 116)
GOLD_D = (196, 124, 52)
CREAM = (255, 240, 210)
EAR = (176, 104, 44)
PINK = (244, 150, 140)

img = Image.new("RGB", (W, W), WALL)
d = ImageDraw.Draw(img, "RGBA")

def sc(v): return v * S
def box(x0,y0,x1,y1): return [sc(x0),sc(y0),sc(x1),sc(y1)]
def ell(x0,y0,x1,y1,**k): d.ellipse(box(x0,y0,x1,y1),**k)
def rrect(x0,y0,x1,y1,r,**k): d.rounded_rectangle(box(x0,y0,x1,y1),radius=sc(r),**k)
def poly(pts,**k): d.polygon([(sc(x),sc(y)) for x,y in pts],**k)
def line(pts,w=5,**k): d.line([(sc(x),sc(y)) for x,y in pts],width=sc(w),joint="curve",**k)
def arc(x0,y0,x1,y1,a0,a1,w=5,**k): d.arc(box(x0,y0,x1,y1),a0,a1,width=sc(w),**k)

# ---------- room ----------
# wall gradient bands
for i in range(40):
    t=i/40
    c=tuple(int(WALL[j]+(WALL2[j]-WALL[j])*t) for j in range(3))
    d.rectangle([0,sc(i*18),W,sc(i*18+18)],fill=c)
# picture frame (tilted, collateral damage) top-left
poly([(88,78),(268,58),(282,196),(102,216)],fill=(255,248,230),outline=INK,width=sc(6))
poly([(112,96),(250,80),(260,178),(122,194)],fill=(168,206,214))
ell(150,104,196,150,fill=(250,205,90))  # sun in picture
poly([(118,190),(180,130),(226,190)],fill=(110,160,110))
poly([(190,190),(238,140),(258,188)],fill=(88,140,96))
# crooked frame right
poly([(770,66),(930,92),(916,214),(756,188)],fill=(255,248,230),outline=INK,width=sc(6))
poly([(790,88),(908,108),(898,192),(780,172)],fill=(246,214,190))
ell(812,104,884,176,fill=CUSH)  # abstract cushion art, ironic
line([(820,140),(876,140)],5,fill=INK)
# floor
d.rectangle([0,sc(700),W,W],fill=FLOOR)
for i,y in enumerate(range(730,1024,52)):
    line([(0,y),(1024,y-14)],3,fill=FLOOR2)
for x in range(60,1024,170):
    line([(x,712),(x-40,1024)],3,fill=(160,104,62))
# rug
ell(90,760,934,1010,fill=(196,74,74),outline=INK,width=sc(5))
ell(140,786,884,986,fill=(222,110,96))
ell(200,812,824,962,fill=(238,196,150))

# ---------- sofa ----------
# shadow
ell(60,660,964,760,fill=(0,0,0,60))
# back
rrect(72,300,952,620,46,fill=SOFA,outline=INK,width=sc(7))
rrect(96,322,928,470,36,fill=SOFA_L)
# back cushions seams
for x in (356,640):
    line([(x,330),(x,600)],5,fill=SOFA_D)
# tuft buttons
for x in (215,498,785):
    for y in (385,475):
        ell(x-9,y-9,x+9,y+9,fill=SOFA_D)
# seat base
rrect(72,560,952,720,30,fill=SOFA_D,outline=INK,width=sc(7))
# left seat cushion knocked askew (tilted, sliding off)
poly([(128,560),(470,516),(492,612),(150,652)],fill=CUSH,outline=INK,width=sc(6))
line([(150,584),(474,542)],4,fill=CUSH_D)
ell(238,556,266,582,fill=CUSH_D)  # cushion button
for sx in range(150,440,38):
    line([(sx,566-(sx-150)//14),(sx+15,564-(sx-150)//14)],3,fill=(255,220,190))
poly([(150,652),(492,612),(492,640),(150,676)],fill=CUSH_D,outline=INK,width=sc(5))
# right EXPLODED cushion propped HIGH on sofa, tear above dog's shoulder line
poly([(690,620),(700,408),(752,378),(884,392),(922,462),(906,620)],fill=CUSH,outline=INK,width=sc(7))
tear=[(726,596),(732,462),(770,520),(794,438),(828,512),(854,452),(878,528),(902,486),(894,596)]
poly(tear,fill=(110,46,34),outline=INK,width=sc(6))
poly([(726,596),(700,508),(732,462),(744,580)],fill=CUSH_D,outline=INK,width=sc(5))
poly([(894,596),(914,500),(878,528),(872,600)],fill=CUSH_D,outline=INK,width=sc(5))
for sx in range(724,892,34):
    line([(sx,410),(sx+14,408)],4,fill=(255,220,190))
# arms
rrect(48,430,168,720,44,fill=SOFA,outline=INK,width=sc(7))
rrect(856,430,976,720,44,fill=SOFA,outline=INK,width=sc(7))
ell(66,438,150,510,fill=SOFA_L)
ell(874,438,958,510,fill=SOFA_L)
# legs
for x in (110,880):
    poly([(x,716),(x+34,716),(x+28,762),(x+6,762)],fill=(90,54,32),outline=INK,width=sc(4))

def fluff(cx,cy,r,outline=True):
    """cotton stuffing: irregular overlapping puffs + fiber strokes (not bubbles)"""
    rng=random.Random(int(cx*7+cy*13+r))
    # shadow base
    ell(cx-r*1.25,cy-r*0.55,cx+r*1.25,cy+r*0.85,fill=FLUFF_SH)
    blobs=[(0,0,1.0),(-0.7,0.22,0.72),(0.72,0.2,0.76),(-0.38,-0.45,0.68),(0.4,-0.44,0.7),(0,0.4,0.78),(-0.95,-0.1,0.5),(0.98,-0.08,0.52)]
    for dx,dy,k in blobs:
        rr=r*k*rng.uniform(0.88,1.12)
        jx,jy=rng.uniform(-0.08,0.08)*r,rng.uniform(-0.08,0.08)*r
        ell(cx+dx*r+jx-rr,cy+dy*r+jy-rr*0.78,cx+dx*r+jx+rr,cy+dy*r+jy+rr*0.78,fill=FLUFF)
    # soft top highlight, no outlines/curls -> cotton, not soap
    ell(cx-r*0.7,cy-r*0.85,cx+r*0.55,cy-r*0.05,fill=(255,255,250))
    # fiber strokes (few, pale)
    for _ in range(4):
        fx=cx+rng.uniform(-0.8,0.8)*r; fy=cy+rng.uniform(-0.4,0.5)*r
        ln=rng.uniform(0.2,0.36)*r; an=rng.uniform(-0.4,0.4)
        line([(fx,fy),(fx+ln*math.cos(an),fy+ln*math.sin(an)-2)],2,fill=(228,216,192))

# stuffing bursting from tear (kept low so dark jagged tear stays visible)
fluff(756,548,38); fluff(838,540,40); fluff(798,592,42)
# flying fluff bits + motion puffs
for (x,y,r) in [(560,430,26),(880,400,30),(930,500,22),(470,470,20),(660,400,20),(790,350,24)]:
    fluff(x,y,r)
for (x,y) in [(600,360),(850,320),(500,390),(920,610)]:
    line([(x-26,y),(x-8,y-6)],4,fill=(190,160,120))
    line([(x-24,y+16),(x-6,y+12)],4,fill=(190,160,120))

# ---------- DOG (proud sit, center) ----------
# tail wagging behind, curled right with fluff on tip
arc(620,700,830,900,300,80,34,fill=GOLD_D)
arc(620,700,830,900,300,80,22,fill=GOLD)
# haunches
ell(318,640,520,920,fill=GOLD,outline=INK,width=sc(7))
ell(504,640,706,920,fill=GOLD,outline=INK,width=sc(7))
# hind paws splayed
ell(296,856,452,928,fill=GOLD_L,outline=INK,width=sc(6))
ell(572,856,728,928,fill=GOLD_L,outline=INK,width=sc(6))
for bx in (350,392,626,668):
    line([(bx,878),(bx,908)],4,fill=INK)
# body chest proud
poly([(372,470),(652,470),(700,880),(324,880)],fill=GOLD,outline=INK,width=sc(7))
ell(372,440,652,640,fill=GOLD)  # shoulders blend
# cream chest blaze (puffed out)
poly([(512,520),(590,610),(572,860),(512,900),(452,860),(434,610)],fill=CREAM)
for i in range(5):  # chest fur zigzag
    y=600+i*58
    line([(470,y),(512,y+26),(554,y)],4,fill=(238,214,170))
# front legs straight & proper
rrect(420,660,486,892,26,fill=GOLD_L,outline=INK,width=sc(6))
rrect(538,660,604,892,26,fill=GOLD_L,outline=INK,width=sc(6))
ell(408,862,500,922,fill=CREAM,outline=INK,width=sc(6))
ell(524,862,616,922,fill=CREAM,outline=INK,width=sc(6))
for bx in (440,466,556,582):
    line([(bx,884),(bx,910)],4,fill=INK)
# torn coral fabric scrap trapped under right front paw (evidence!)
poly([(556,902),(624,884),(652,906),(706,888),(728,922),(680,934),(700,958),(612,960),(578,936),(548,934)],fill=CUSH,outline=INK,width=sc(5))
fluff(650,922,26)
line([(580,916),(640,908)],3,fill=CUSH_D)

# ears (long floppy, clearly outside head silhouette)
poly([(404,226),(318,268),(292,430),(300,540),(336,516),(352,572),(392,532),(438,500),(446,300)],fill=EAR,outline=INK,width=sc(7))
poly([(620,226),(706,268),(732,430),(724,540),(688,516),(672,572),(632,532),(586,500),(578,300)],fill=EAR,outline=INK,width=sc(7))
for i in range(3):
    line([(352+i*26,320),(338+i*26,500)],4,fill=(146,82,34))
    line([(672-i*26,320),(686-i*26,500)],4,fill=(146,82,34))
# head (big, wide & round)
ell(334,166,690,516,fill=GOLD,outline=INK,width=sc(8))
ell(378,190,646,344,fill=GOLD_L)  # forehead light
ell(424,360,600,512,fill=CREAM)  # muzzle base (outlined below)
# muzzle
ell(424,360,600,512,fill=CREAM,outline=INK,width=sc(6))
# nose
ell(472,372,552,432,fill=(52,34,30),outline=INK,width=sc(5))
ell(488,382,518,402,fill=(255,255,255,170))
# mouth: sheepish grin showing teeth, shifted guilty
arc(448,414,576,492,15,165,6,fill=INK)
poly([(468,452),(556,452),(548,486),(512,496),(476,486)],fill=(255,255,255),outline=INK,width=sc(4))
for bx in (492,516,538):
    line([(bx,454),(bx,486)],3,fill=(190,190,190))
# tongue tip peeking side (nervous)
ell(540,470,584,516,fill=PINK,outline=INK,width=sc(4))
line([(562,482),(562,506)],3,fill=(214,110,104))
# eyes: SIDE-EYE up-left, avoiding viewer; lots of white on right
for (ex) in (448,576):
    ell(ex-44,266,ex+44,346,fill=(255,255,255),outline=INK,width=sc(6))
    ell(ex-44,266,ex+2,318,fill=(62,38,24))           # iris hard in up-left corner
    ell(ex-36,274,ex-16,294,fill=(255,255,255))       # highlight
    arc(ex-48,250,ex+48,332,185,335,7,fill=INK)       # upper lid
    # lower lid guilty crease
    arc(ex-36,306,ex+36,352,20,160,3,fill=GOLD_D)
# asymmetric brows: left high innocent, right lower worried
arc(396,210,500,274,195,335,9,fill=INK)
arc(528,234,628,290,205,345,9,fill=INK)
# forehead worry wrinkles
arc(462,216,562,262,200,340,4,fill=GOLD_D)
# blush
ell(392,392,452,432,fill=(244,150,140,110))
ell(572,392,632,432,fill=(244,150,140,110))

# crooked halo: "total angel, obviously" (tilted = the lie) + guilty sweat drop
halo=Image.new("RGBA",(sc(340),sc(120)),(0,0,0,0)); hd=ImageDraw.Draw(halo)
hd.ellipse([sc(18),sc(28),sc(322),sc(92)],outline=(245,183,49,255),width=sc(17))
hd.ellipse([sc(18),sc(28),sc(322),sc(92)],outline=(255,222,120,255),width=sc(7))
halo=halo.rotate(-11,expand=True,resample=Image.BICUBIC)
img.paste(halo,(sc(512)-halo.width//2,sc(26)),halo); d=ImageDraw.Draw(img,"RGBA")
poly([(752,220),(772,272),(752,298),(732,272)],fill=(140,200,235),outline=INK,width=sc(4))
ell(742,266,758,288,fill=(210,238,252))
# EVIDENCE on dog: fluff hat, fluff on nose, fluff beard, paw fluff
fluff(512,168,52)
fluff(452,150,34); fluff(578,152,36)
fluff(512,368,24)            # on nose bridge
fluff(430,486,30)            # cheek beard left
fluff(610,700,34)            # stuck on chest side
fluff(452,876,26)            # on paw

# FOREGROUND torn cushion shell on floor (the corpse of the crime, unmissable)
poly([(70,780),(96,738),(300,724),(344,760),(336,884),(300,916),(96,918),(62,872)],fill=CUSH,outline=INK,width=sc(7))
poly([(96,918),(300,916),(336,884),(330,920),(290,948),(104,946)],fill=CUSH_D,outline=INK,width=sc(5))
tear2=[(118,862),(150,782),(192,828),(222,762),(258,822),(292,778),(306,852),(240,884),(160,884)]
poly(tear2,fill=(110,46,34),outline=INK,width=sc(6))
for sx in range(112,300,36):
    line([(sx,756),(sx+15,752)],4,fill=(255,220,190))
fluff(186,806,42); fluff(268,830,38); fluff(340,884,36)
# floor fluff field (explosion radius)
floor_fluff=[(180,700,40),(800,720,48),(884,800,44),
             (760,850,38),(860,920,42),(700,950,36),
             (512,968,30),(420,956,32)]
for x,y,r in floor_fluff: fluff(x,y,r)
# small fiber tufts (elongated, sparse)
for _ in range(22):
    x=random.uniform(70,954); y=random.uniform(660,985); r=random.uniform(10,22)
    ell(x-r,y-r*0.45,x+r,y+r*0.45,fill=FLUFF)
    line([(x-r*0.6,y),(x+r*0.6,y-3)],2,fill=(216,202,178))

out = img.resize((1024,1024), Image.LANCZOS)
out.save("entry.png", optimize=True)
print("saved entry.png")
