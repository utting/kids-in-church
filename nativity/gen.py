import random, math
random.seed(5)
o=[]
a=o.append
def hit(cx,cy,w,h): return f'<rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" fill="transparent"/>'
def eye(x,y,r=6): return f'<g transform="translate({x},{y})"><g class="eye"><circle r="{r}" fill="#2b1d14"/><circle cx="{r*.35}" cy="{-r*.35}" r="{r*.35}" fill="#fff"/></g></g>'
def face(y,r,skin):
    return (f'<circle cy="{y}" r="{r}" fill="{skin}"/>'+eye(-r*.36,y-r*.08,r*.13)+eye(r*.36,y-r*.08,r*.13)+
     f'<path d="M{-r*.35} {y+r*.33}Q0 {y+r*.68} {r*.35} {y+r*.33}" stroke="#7a3b2a" stroke-width="{r*.1}" fill="none" stroke-linecap="round"/>'
     f'<circle cx="{-r*.6}" cy="{y+r*.25}" r="{r*.17}" fill="#e8776b" opacity=".45"/><circle cx="{r*.6}" cy="{y+r*.25}" r="{r*.17}" fill="#e8776b" opacity=".45"/>')
def P(x,y,cls,inner,hidden=False):
    return f'<g transform="translate({x},{y})"><g class="p {cls}"'+(' opacity="0"' if hidden else '')+f'>{inner}</g></g>'
def shades(x,y,k=1):
    return P(x,y,'shades',f'<g transform="scale({k})"><path d="M-30 -9H30" stroke="#111" stroke-width="5"/><rect x="-30" y="-11" width="25" height="21" rx="8" fill="#111"/><rect x="5" y="-11" width="25" height="21" rx="8" fill="#111"/><path d="M-24 -5l8 0M11 -5l8 0" stroke="#fff" stroke-width="3"/></g>',True)
def star(r1,r2,n=5):
    return "M"+"L".join(f"{(r1 if i%2==0 else r2)*math.sin(i*math.pi/n):.1f} {-(r1 if i%2==0 else r2)*math.cos(i*math.pi/n):.1f}" for i in range(2*n))+"Z"

a('<svg id="s" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid meet" xmlns="http://www.w3.org/2000/svg">')
a('<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1" gradientUnits="objectBoundingBox"><stop offset="0" stop-color="#040820"/><stop offset=".75" stop-color="#111c4a"/><stop offset="1" stop-color="#2b2f60"/></linearGradient><radialGradient id="glow"><stop offset="0" stop-color="#fff6b0" stop-opacity=".95"/><stop offset="1" stop-color="#ffd54a" stop-opacity="0"/></radialGradient></defs>')
a('<rect id="bg" x="-900" y="-700" width="3400" height="1400" fill="url(#sky)"/><g id="world">')
for i in range(380):
    a(f'<circle class="tw" cx="{random.uniform(-3400,2100):.0f}" cy="{random.uniform(-350,520):.0f}" r="{random.uniform(1.5,4):.1f}" fill="#fff" style="animation-delay:-{random.random()*4:.1f}s"/>')
a('<path d="M-3600 470Q-2900 420 -2450 560T-1650 640T-800 500Q-450 500 -200 590T220 610T900 570T1600 590T2500 560V900H-3600Z" fill="#453a5e"/>')
a('<path d="M-3600 640Q-2700 600 -2250 690T-1300 690T-550 620T0 660T700 660T1600 640T2500 680V1500H-3600Z" fill="#8a6943"/>')
a('<path d="M-3600 800Q-2400 760 -1600 815T-500 780T200 775T800 810T2500 790V1500H-3600Z" fill="#775735"/>')

# moon
a('<g class="t" data-k="moon" transform="translate(1430,120)"><g class="a">'+hit(0,0,170,170)+'<circle r="62" fill="#fdf3c4"/><circle cx="20" cy="-18" r="13" fill="#eadca0"/>'+eye(-22,-4,7)+eye(14,4,7)+'<path d="M-26 24Q-6 42 16 30" stroke="#8a7440" stroke-width="6" fill="none" stroke-linecap="round"/>'+P(-4,34,'yawn','<ellipse rx="19" ry="23" fill="#5c3b2a"/><ellipse cy="10" rx="11" ry="8" fill="#e0607a"/>',True)
  +P(0,-45,'cap','<path d="M-58 4Q-20 -80 55 -48Q85 -35 82 10Q60 -28 50 6Q0 -18 -58 4Z" fill="#e2455a"/><path d="M-60 6Q0 -20 52 8" stroke="#fff" stroke-width="14" fill="none" stroke-linecap="round"/><circle cx="82" cy="14" r="15" fill="#fff"/>',True)+'</g></g>')

# stable
a('<g><path d="M505 385L800 235L1095 385V720H505Z" fill="#4a2f22"/>')
for x in range(545,1095,55): a(f'<path d="M{x} 390V715" stroke="#3b241a" stroke-width="5"/>')
a('<ellipse cx="800" cy="630" rx="260" ry="190" fill="url(#glow)" opacity=".45"/>')
a('<rect x="488" y="370" width="34" height="370" fill="#8a5a34"/><rect x="1078" y="370" width="34" height="370" fill="#8a5a34"/>')
a('<path d="M430 405L800 205L1170 405L1150 440L800 255L450 440Z" fill="#a96f3d" stroke="#6e4424" stroke-width="7" stroke-linejoin="round"/>')
for i in range(70):
    x=random.uniform(470,1130); y=405-(370-abs(x-800))*.54-4
    a(f'<path d="M{x:.0f} {y+18:.0f}l{random.uniform(-14,14):.0f} {random.uniform(14,34):.0f}" stroke="#e5bd58" stroke-width="5" stroke-linecap="round"/>')
a('</g>')

# star
a('<g class="t" data-k="star" transform="translate(800,112)"><g class="a">'+hit(0,0,220,200)+'<circle class="pulse" r="130" fill="url(#glow)"/><path d="M0 -40L14 90L0 150L-14 90Z" fill="#fff3a6" opacity=".6"/>'
  f'<path d="{star(92,36,8)}" fill="#ffe14d" stroke="#fff8c9" stroke-width="5" stroke-linejoin="round"/>'+eye(-14,-6,7)+eye(14,-6,7)+'<path d="M-15 10Q0 25 15 10" stroke="#9a6b00" stroke-width="5" fill="none" stroke-linecap="round"/></g></g>')

# angel
wing='M0 0C40 -90 135 -105 130 -60C155 -45 125 -10 100 -12C115 15 75 30 55 18C55 42 15 40 0 25Z'
a('<g class="t" data-k="angel" transform="translate(385,215)"><g class="a"><g class="float">'+hit(0,0,260,240))
for side,cls in ((1,'wr'),(-1,'wl')):
    a(f'<g transform="translate({side*20},-5) scale({side},1)"><g class="wing"><path d="{wing}" fill="#f4f7ff" stroke="#c3ccf0" stroke-width="5"/></g></g>')
a('<path d="M-28 -12Q0 -28 28 -12L62 110Q0 135 -62 110Z" fill="#fff" stroke="#d9def5" stroke-width="4"/><path d="M-30 30Q0 45 30 30" stroke="#f2c84b" stroke-width="8" fill="none"/>')
a('<circle cy="-55" r="47" fill="#e8b44a"/>'+face(-48,36,'#f6cba6')+''+P(0,-112,'ring','<ellipse rx="36" ry="10" fill="none" stroke="#ffe14d" stroke-width="8"/>')+'</g></g></g>')

# donkey (faces right)
def beast(k,x,y,s,body,dark,extra,head,flip=1):
    a(f'<g class="t" data-k="{k}" transform="translate({x},{y}) scale({s*flip},{s})"><g class="a">'+hit(10,-90,250,230))
    a(f'<g transform="translate(-92,-105)"><g class="tail"><path d="M0 0Q-35 30 -25 80" stroke="{dark}" stroke-width="12" fill="none" stroke-linecap="round"/><circle cx="-25" cy="82" r="13" fill="#3a2a20"/></g></g>')
    for lx in (-70,-35,25,55): a(f'<g transform="translate({lx+12},-65)"><g class="p leg"><rect x="-12" y="-5" width="24" height="72" rx="10" fill="{dark}"/></g></g>')
    a(f'<ellipse cy="-92" rx="100" ry="55" fill="{body}"/>{extra}<g transform="translate(62,-115)"><g class="head">{head}</g></g></g></g>')
dhead=('<path d="M-25 10L15 -65L60 -40L30 25Z" fill="#9b9ba6"/>'
 '<ellipse cx="45" cy="-55" rx="50" ry="42" fill="#9b9ba6"/><ellipse cx="78" cy="-35" rx="34" ry="28" fill="#e6e1dc"/><circle cx="86" cy="-42" r="5" fill="#4a3b36"/>'
 '<g transform="translate(25,-88)"><g class="ear"><path d="M0 0Q-30 -35 -18 -85Q12 -55 14 -5Z" fill="#9b9ba6"/><path d="M-1 -12Q-18 -35 -13 -65Q3 -42 5 -12Z" fill="#e0b0b0"/></g></g>'
 '<g transform="translate(55,-85)"><g class="ear"><path d="M0 0Q0 -50 30 -82Q40 -40 20 5Z" fill="#9b9ba6"/><path d="M6 -10Q8 -40 24 -62Q28 -35 17 -8Z" fill="#e0b0b0"/></g></g>'+eye(47,-68,8)+'<path d="M64 -20Q78 -12 92 -22" stroke="#4a3b36" stroke-width="4" fill="none"/>')
beast('donkey',448,690,1.0,'#9b9ba6','#83838f','',dhead)
chead=('<ellipse cx="20" cy="-30" rx="50" ry="55" fill="#f3ede4"/><path d="M-5 -75Q-35 -95 -28 -120" stroke="#e8d29a" stroke-width="14" fill="none" stroke-linecap="round"/><path d="M45 -75Q75 -95 68 -120" stroke="#e8d29a" stroke-width="14" fill="none" stroke-linecap="round"/>'
 '<g transform="translate(-25,-55)"><g class="ear"><ellipse cx="-20" cy="0" rx="28" ry="14" fill="#8b5a3c"/></g></g><g transform="translate(65,-55)"><g class="ear"><ellipse cx="20" cy="0" rx="28" ry="14" fill="#8b5a3c"/></g></g>'
 '<path d="M30 -82Q75 -70 68 -30Q35 -35 30 -82Z" fill="#8b5a3c"/><ellipse cx="20" cy="2" rx="48" ry="32" fill="#f2b5ac"/><circle cx="4" cy="-2" r="7" fill="#9c5a55"/><circle cx="36" cy="-2" r="7" fill="#9c5a55"/>'+eye(0,-45,8)+eye(42,-45,8)+P(20,20,'tongue','<path d="M0 2C-2 46 42 30 17 -20" stroke="#e0607a" stroke-width="19" fill="none" stroke-linecap="round"/>',True))
beast('cow',1122,688,1.0,'#f3ede4','#d9d0c3','<path d="M-60 -130q40 -20 60 10t-20 45t-45 -10z" fill="#8b5a3c"/><ellipse cx="30" cy="-70" rx="30" ry="22" fill="#8b5a3c"/>',chead,-1)

# Mary
def person(k,x,y,robe,trim,skin,inner,head_extra,hairback='',arm='',w=210,s=1):
    a(f'<g class="t" data-k="{k}" transform="translate({x},{y}) scale({s})"><g class="a">'+hit(0,-120,w if w else 210,260))
    a(f'{hairback}<path d="M-45 -135Q0 -160 45 -135L78 0Q0 22 -78 0Z" fill="{robe}"/>{inner}<g transform="translate(0,-145)"><g class="head">{head_extra[0]}{face(-32,40,skin)}{head_extra[1]}</g></g>{arm}</g></g>')
def arm(side,robe,skin,held='',):
    return f'<g transform="translate({side*38},-122)"><g class="arm"><path d="M0 0Q{side*30} 25 {side*34} 58" stroke="{robe}" stroke-width="26" fill="none" stroke-linecap="round"/>{held}{P(side*35,64,'mitt',f'<circle r="13" fill="{skin}"/>')}</g></g>'
person('mary',682,768,'#3d6fd1','#fff','#d9a577','<path d="M-16 -140L16 -140L30 8L-30 8Z" fill="#f4ecdc"/>',
  ('<path d="M-52 20Q-70 -92 0 -92Q70 -92 52 20Q0 40 -52 20Z" fill="#7fa8ee"/>','<path d="M-38 -48Q0 -82 38 -48Q30 -72 0 -74Q-30 -72 -38 -48Z" fill="#5a3522"/>'+P(0,-15,'oh','<ellipse rx="14" ry="13" fill="#7a3b2a"/>',True)),
  arm=arm(-1,'#3d6fd1','#d9a577')+arm(1,'#3d6fd1','#d9a577'))
lantern='<g transform="translate(36,66)"><circle class="lglow" r="70" fill="url(#glow)" opacity=".5"/><path d="M0 0V16" stroke="#3a2a20" stroke-width="5"/><rect x="-18" y="14" width="36" height="44" rx="8" fill="#ffd45c" stroke="#3a2a20" stroke-width="6"/></g>'
person('joseph',925,762,'#8a5a3c','#c79a5b','#b98059','<path d="M-52 -90Q0 -70 52 -90" stroke="#d9a85b" stroke-width="14" fill="none"/>',
  ('<path d="M-48 5Q-60 -88 0 -88Q60 -88 48 5Z" fill="#c9774a"/>',P(0,-20,'beard','<g transform="translate(0,20)"><path d="M-37 -30Q-40 25 0 30Q40 25 37 -30Q25 -2 12 -10Q0 -16 -12 -10Q-25 -2 -37 -30Z" fill="#4a2c1c"/></g>')+'<path d="M-12 -12Q0 -1 12 -12" stroke="#f3c0a0" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M-41 -52Q0 -68 41 -52" stroke="#f4ecdc" stroke-width="10" fill="none"/>'),
  arm=arm(-1,'#8a5a3c','#b98059')+arm(1,'#8a5a3c','#b98059',lantern),s=1.08)

# camel
a('<g class="t" data-k="camel" transform="translate(1440,628)"><g class="a">'+hit(-10,-105,260,250))
for lx in (-70,-40,30,58): a(f'<g transform="translate({lx+10},-65)"><g class="p leg"><rect x="-10" y="-5" width="20" height="100" rx="9" fill="#b9853f"/></g></g>')
a('<path d="M-95 -70Q-95 -125 -55 -125Q-30 -190 5 -125Q40 -175 70 -118Q100 -70 40 -58H-55Q-95 -55 -95 -70Z" fill="#d29d52"/><path d="M-45 -128H45L55 -80H-55Z" fill="#b83b4b"/><path d="M-55 -80H55" stroke="#f2c84b" stroke-width="10"/>')
a('<g transform="translate(-75,-100)"><g class="head"><path d="M0 0Q-55 -5 -48 -95" stroke="#d29d52" stroke-width="34" fill="none" stroke-linecap="round"/><ellipse cx="-62" cy="-105" rx="42" ry="28" fill="#d29d52"/><ellipse cx="-90" cy="-97" rx="22" ry="19" fill="#e3bb7c"/><path d="M-35 -125l8 -26l12 26z" fill="#b9853f"/>'+eye(-62,-115,7)+P(-108,-94,'gum','<circle cx="-46" r="48" fill="#ff8fc4" stroke="#d9579a" stroke-width="5"/><path d="M-72 -22Q-60 -36 -42 -36" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"/>',True)+'<g transform="translate(-90,-90)"><g class="jaw"><path d="M-16 0Q0 12 16 0" stroke="#6e4a20" stroke-width="5" fill="none"/></g></g></g></g></g></g>')

# kings
def king(k,x,y,robe,skin,gift,beard,extra=''):
    crown='<path d="M-36 -62L-40 -108L-18 -86L0 -116L18 -86L40 -108L36 -62Z" fill="#ffd23c" stroke="#b9860f" stroke-width="4" stroke-linejoin="round"/><circle cy="-76" r="6" fill="#e2455a"/>'
    held=f'<g transform="translate(-30,-72)"><g class="gift">{gift}</g></g>'
    a(f'<g class="t" data-k="{k}" transform="translate({x},{y}) scale(.98)"><g class="a">'+hit(0,-125,118,290))
    a(f'<path d="M-40 -135Q0 -158 40 -135L58 0Q0 18 -58 0Z" fill="{robe}"/><path d="M-55 -8Q0 10 55 -8" stroke="#ffd23c" stroke-width="11" fill="none"/><path d="M0 -140V5" stroke="#ffd23c" stroke-width="8"/><g transform="translate(0,-145)"><g class="head">{face(-32,37,skin)}{beard}{P(0,-62,"crown",'<g transform="translate(0,62)">'+crown+'</g>')}</g></g>{held}<circle cx="-44" cy="-68" r="12" fill="{skin}"/><circle cx="-14" cy="-68" r="12" fill="{skin}"/>{extra}</g></g>')
beardw='<path d="M-33 -22Q-30 30 0 36Q30 30 33 -22Q20 -4 0 -12Q-20 -4 -33 -22Z" fill="#e9e4da"/>'
beardb='<path d="M-32 -20Q-25 18 0 20Q25 18 32 -20Q20 -5 0 -11Q-20 -5 -32 -20Z" fill="#2b1a12"/>'
king('king1',1205,782,'#8e3fa8','#f0c29c','<rect x="-30" y="-20" width="60" height="42" rx="5" fill="#ffd23c" stroke="#a8780c" stroke-width="5"/><g class="lid"><rect x="-33" y="-36" width="66" height="18" rx="6" fill="#ffe680" stroke="#a8780c" stroke-width="5"/></g>',beardw)
king('king2',1335,815,'#c23b3b','#7a4a2e','<path d="M-22 22Q-38 -12 0 -20Q38 -12 22 22Z" fill="#43b7a5" stroke="#1d6e62" stroke-width="5"/><g class="lid"><path d="M-14 -20Q0 -46 14 -20Z" fill="#ffd23c"/><circle cy="-42" r="7" fill="#ffd23c"/></g>','')
king('king3',1475,785,'#2f8a55','#c68a5e','<rect x="-20" y="-16" width="40" height="40" rx="14" fill="#d9822b" stroke="#8a4d12" stroke-width="5"/><g class="lid"><rect x="-13" y="-34" width="26" height="18" rx="5" fill="#ffd23c" stroke="#8a4d12" stroke-width="4"/></g>',beardb,P(-30,-92,'frog','<ellipse rx="27" ry="19" fill="#58c33f"/><circle cx="-13" cy="-18" r="11" fill="#58c33f"/><circle cx="13" cy="-18" r="11" fill="#58c33f"/><circle cx="-13" cy="-19" r="6" fill="#fff"/><circle cx="13" cy="-19" r="6" fill="#fff"/><circle cx="-13" cy="-19" r="3" fill="#111"/><circle cx="13" cy="-19" r="3" fill="#111"/><path d="M-13 2Q0 13 13 2" stroke="#1f5a14" stroke-width="3" fill="none"/><path d="M-30 14h18M12 14h18" stroke="#3f9a2c" stroke-width="9" stroke-linecap="round"/>',True))

# shepherd
crook='<path d="M34 120V-60Q34 -90 60 -88Q80 -84 76 -62" stroke="#7a4a22" stroke-width="12" fill="none" stroke-linecap="round"/>'
person('shepherd',190,765,'#6f8f4e','#fff','#d09a6c','<path d="M-55 -75Q0 -58 55 -75" stroke="#6e4424" stroke-width="13" fill="none"/>',
  (P(0,-40,'hat','<g transform="translate(0,40)"><path d="M-47 0Q-58 -86 0 -86Q58 -86 47 0Z" fill="#e8dcc0"/></g>'),P(0,-40,'hat','<g transform="translate(0,40)"><path d="M-40 -54Q0 -68 40 -54" stroke="#b8503c" stroke-width="11" fill="none"/></g>')+'<ellipse cx="14" cy="-62" rx="9" ry="4" fill="#fff" opacity=".5"/>'),
  arm=arm(-1,'#6f8f4e','#d09a6c')+arm(1,'#6f8f4e','#d09a6c',crook),s=1.05,
  hairback=P(-28,4,'footL','<ellipse cy="12" rx="23" ry="13" fill="#5a3a22"/>',True)+P(28,4,'footR','<ellipse cy="12" rx="23" ry="13" fill="#5a3a22"/>',True))

def sheep(k,x,y,s,flip=1):
    a(f'<g class="t" data-k="{k}" transform="translate({x},{y}) scale({s*flip},{s})"><g class="a">'+hit(10,-60,200,160))
    a('<g transform="translate(0,3)"><g class="p legs">')
    for lx in (-45,-20,15,38): a(f'<rect x="{lx}" y="-38" width="13" height="38" rx="5" fill="#3d332f"/>')
    a('</g></g><g class="p body">')
    a('<ellipse cy="-58" rx="52" ry="32" fill="#f4b9b0"/><path d="M-50 -55H18Q10 -22 -16 -26Q-44 -28 -50 -55Z" fill="#e2455a"/>'+''.join(f'<circle cx="{u}" cy="{v}" r="4" fill="#fff"/>' for u,v in ((-36,-46),(-16,-36),(2,-47),(-18,-50))))
    a('<g transform="translate(0,-60)"><g class="p wool"><g transform="translate(0,60)">')
    for cx,cy,r in ((-45,-55,32),(-20,-75,36),(18,-77,36),(45,-58,32),(20,-42,32),(-18,-42,32),(0,-60,45)): a(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fbf7ef"/>')
    a('</g></g></g>')
    a('<g transform="translate(48,-70)"><g class="head"><ellipse cx="20" cy="-12" rx="31" ry="36" fill="#4a3d38"/><g transform="translate(-4,-28)"><g class="ear"><ellipse cx="-12" rx="19" ry="10" fill="#4a3d38"/></g></g><g transform="translate(44,-28)"><g class="ear"><ellipse cx="12" rx="19" ry="10" fill="#4a3d38"/></g></g><circle cx="12" cy="-46" r="16" fill="#fbf7ef"/><circle cx="32" cy="-45" r="14" fill="#fbf7ef"/>'
      '<circle cx="9" cy="-20" r="10" fill="#fff"/><circle cx="33" cy="-20" r="10" fill="#fff"/>'+eye(10,-19,6)+eye(32,-19,6)+'<path d="M11 6Q21 15 31 6" stroke="#f3b9b0" stroke-width="5" fill="none" stroke-linecap="round"/></g></g></g></g></g>')
sheep('sheep1',330,845,1.05)
fence=P(125,0,'fence','<path d="M-24 4V-72M24 4V-72M-36 -54H36M-36 -28H36" stroke="#c99155" stroke-width="12" stroke-linecap="round"/>',True)
i=max(j for j,t in enumerate(o) if 'data-k="sheep1"' in t); o[i]=o[i].replace('<g class="a">',fence+'<g class="a">',1)
sheep('sheep2',115,868,.85)

# manger + baby
a('<g class="t" data-k="baby" transform="translate(805,838)"><g class="a">'+hit(0,-60,220,170)+'<circle class="halo pulse" cy="-90" r="120" fill="url(#glow)" opacity=".7"/>')
a('<path d="M-80 -45L62 25M80 -45L-62 25" stroke="#7a4a26" stroke-width="18" stroke-linecap="round"/>')
a('<g transform="translate(0,-92)"><g class="baby"><ellipse cx="14" cy="5" rx="70" ry="30" fill="#fff"/><path d="M-5 -20Q30 25 78 -2M15 -24Q40 5 82 -8" stroke="#d5ddf2" stroke-width="5" fill="none"/><g transform="translate(-48,-12)">'+face(0,34,'#f2c29a')+'<path d="M-6 -32q8 -14 16 -3" stroke="#6b3f22" stroke-width="6" fill="none" stroke-linecap="round"/></g>'+P(72,2,'foot','<ellipse cx="9" rx="15" ry="11" fill="#f2c29a"/>')+P(62,-14,'foot2','<ellipse cx="9" rx="15" ry="11" fill="#f2c29a"/>')+'<g transform="translate(5,-8)"><g class="hand"><circle cy="-12" r="11" fill="#f2c29a"/></g></g></g></g>')
a('<path d="M-108 -72H108L80 -12H-80Z" fill="#a96f3d" stroke="#6e4424" stroke-width="7" stroke-linejoin="round"/><path d="M-94 -45H94" stroke="#6e4424" stroke-width="5"/>')
for i in range(34):
    x=random.uniform(-100,100)
    a(f'<path d="M{x:.0f} -64l{random.uniform(-20,20):.0f} {random.uniform(-16,14):.0f}" stroke="#f0cb62" stroke-width="5" stroke-linecap="round"/>')
a('</g></g>')
exec(open('valley.py').read())
a('<g id="fx" pointer-events="none"></g></g></svg>')
svg="".join(o)
open('assets/index.html','w').write(open('page.html').read().replace('<!--SVG-->',svg))
