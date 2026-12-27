# The valley: a second scene, 2400 units to the left of the stable.
a('<g transform="translate(-2400,0)">')
# scrawny trees
def tree(k,x,y,sc,extra=''):
    a(f'<g class="t" data-k="{k}" transform="translate({x},{y}) scale({sc})"><g class="a">'+hit(0,-130,170,270)+extra+
      '<path d="M0 0C-6 -60 10 -100 -2 -160L-8 -235M-2 -105L-58 -165L-66 -205M-35 -141L-72 -148M2 -135L52 -185L58 -230M30 -163L70 -172M-4 -185L28 -228" stroke="#1d1512" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g></g>')
owl=P(34,-105,'owl','<ellipse rx="30" ry="38" fill="#a9773f"/><path d="M-26 -24L-24 -52L-6 -34ZM26 -24L24 -52L6 -34Z" fill="#a9773f"/><ellipse cy="12" rx="18" ry="22" fill="#e6c891"/><circle cx="-11" cy="-12" r="12" fill="#fff"/><circle cx="11" cy="-12" r="12" fill="#fff"/>'+eye(-11,-12,7)+eye(11,-12,7)+'<path d="M-6 0L0 12L6 0Z" fill="#ffb02e"/>',True)
tree('tree1',150,665,1.15,owl)
tree('tree2',1140,640,.8,owl)
tree('tree3',560,625,.7,owl)

# wolf, watching from the far ridge (faces left)
a('<g class="t" data-k="wolf" transform="translate(1390,545) scale(.78)"><g class="a">'+hit(-10,-70,240,190)+'<g class="p face">')
a('<g transform="translate(62,-70)"><g class="p wtail"><path d="M0 0Q65 -5 85 45Q40 55 -5 22Z" fill="#6d7388" stroke="#c3c8da" stroke-width="3"/></g></g>')
for lx in (-52,-24,26,52): a(f'<g transform="translate({lx},-45)"><g class="p leg"><rect x="-8" y="-5" width="17" height="52" rx="7" fill="#596075"/></g></g>')
a('<ellipse cy="-62" rx="80" ry="34" fill="#7b8298" stroke="#c3c8da" stroke-width="3"/><g transform="translate(-62,-78)"><g class="p head"><path d="M-30 -28L-30 -76L-4 -40ZM8 -40L28 -74L34 -26Z" fill="#7b8298" stroke="#c3c8da" stroke-width="3"/><ellipse rx="44" ry="37" fill="#7b8298" stroke="#c3c8da" stroke-width="3"/><path d="M-32 -6L-82 14L-30 28Z" fill="#aab0c2"/><circle cx="-80" cy="13" r="8" fill="#111"/>'
  '<circle cx="-18" cy="-10" r="10" fill="#ffe14d"/><circle cx="10" cy="-10" r="10" fill="#ffe14d"/>'+eye(-19,-10,5)+eye(9,-10,5)+'<path d="M-32 -26L-8 -18M26 -24L2 -18" stroke="#2b2f3d" stroke-width="5" stroke-linecap="round"/></g></g></g></g></g>')

# flock
def vsheep(k,x,y,sc,flip=1): sheep(k,x,y,sc,flip)
vsheep('v_sheep0',215,697,.75)
vsheep('v_sheep1',130,775,.9,1)
vsheep('v_sheep2',1190,745,.8,-1)

# shepherds round the fire
def sitter(k,x,y,robe,skin,cloth,band,beard,prop=''):
    a(f'<g class="t" data-k="{k}" transform="translate({x},{y}) scale(1.05)"><g class="a">'+hit(0,-105,160,230))
    a(P(0,0,'stand',f'<path d="M-42 -75H42L58 4Q0 18 -58 4Z" fill="{robe}"/>',True))
    a(f'<g class="p sit"><ellipse cy="-20" rx="74" ry="28" fill="{robe}" stroke="#00000033" stroke-width="4"/><ellipse cx="-40" cy="0" rx="22" ry="11" fill="#5a3a22"/><ellipse cx="40" cy="0" rx="22" ry="11" fill="#5a3a22"/></g>')
    a(f'<g class="p top"><path d="M-40 -108Q0 -130 40 -108L48 -26Q0 -10 -48 -26Z" fill="{robe}"/><path d="M-45 -55Q0 -40 45 -55" stroke="#4a2c1c" stroke-width="10" fill="none"/>'
      f'<g transform="translate(0,-115)"><g class="p head"><path d="M-46 0Q-56 -84 0 -84Q56 -84 46 0Z" fill="{cloth}"/>{face(-30,37,skin)}{beard}<path d="M-39 -52Q0 -66 39 -52" stroke="{band}" stroke-width="10" fill="none"/>'
      +P(0,-12,'oh','<ellipse rx="13" ry="15" fill="#5c2b22"/>',True)+'</g></g>')
    for side in (-1,1):
        a(f'<g transform="translate({side*34},-93)"><g class="p arm arm{"L" if side<0 else "R"}">'+(prop if side==-1 else '')+f'<path d="M0 0Q{side*30} 20 {side*14} 50" stroke="{robe}" stroke-width="23" fill="none" stroke-linecap="round"/><circle cx="{side*12}" cy="53" r="13" fill="{skin}"/></g></g>')
    a('</g></g></g>')
beard='<path d="M-33 -22Q-30 26 0 32Q30 26 33 -22Q20 -4 0 -11Q-20 -4 -33 -22Z" fill="#cfc8bd"/>'
def flame(sc): return f'<g transform="scale({sc})"><g class="flame"><path d="M-30 0Q-42 -35 -8 -82Q-6 -50 10 -62Q14 -40 24 -48Q48 -12 26 0Z" fill="#ff8a1f"/><path d="M-14 0Q-22 -26 2 -48Q4 -26 16 -30Q28 -10 12 0Z" fill="#ffe25a"/></g></g>'
# the fire-stick the first shepherd snatches up
stick=P(-12,53,'brand','<path d="M14 14L-46 -62" stroke="#6b4326" stroke-width="13" stroke-linecap="round"/><g transform="translate(-48,-62) rotate(-38)">'+flame(.85)+'</g>',True)
# third shepherd's bread on a toasting stick and second one's pipe
pipe=P(-12,53,'pipe','<path d="M-4 -8L58 -26" stroke="#d9a85b" stroke-width="11" stroke-linecap="round"/><path d="M12 -13l1 1M28 -18l1 1M44 -22l1 1" stroke="#5a3a22" stroke-width="5" stroke-linecap="round"/>',True)
toast=P(-12,53,'toast','<path d="M0 0L-95 -8" stroke="#6b4326" stroke-width="8" stroke-linecap="round"/><ellipse class="bread" cx="-98" cy="-8" rx="24" ry="19" fill="#e8b76a" stroke="#a9712f" stroke-width="5"/>'+P(-98,-20,'burn',flame(.6),True),True)
sitter('v_shepC',768,708,'#8b4f7a','#c68a5e','#d9d2c4','#2f8a55',beard,pipe)
# fire
a('<g class="t" data-k="v_fire" transform="translate(765,812)"><g class="a">'+hit(0,-50,170,130)+'<circle class="pulse" cy="-40" r="230" fill="url(#glow)" opacity=".55"/>'
  +''.join(f'<ellipse cx="{x}" cy="{y}" rx="20" ry="13" fill="#6b6672"/>' for x,y in ((-64,2),(-34,14),(0,18),(34,14),(64,2)))
  +'<path d="M-55 -8L50 8M55 -8L-50 8" stroke="#5a3620" stroke-width="18" stroke-linecap="round"/>'+P(0,0,'blaze',flame(1.35))+'</g></g>')
sitter('v_shepA',575,803,'#3f6fa8','#d9a577','#c9774a','#f4ecdc','',stick)
sitter('v_shepB',965,806,'#6f8f4e','#d09a6c','#e8dcc0','#b8503c','',toast)
vsheep('v_sheep3',330,862,.95)
vsheep('v_sheep4',1215,860,1.0,-1)
vsheep('v_sheep5',1420,790,.7,-1)

# way back to the stable
a('<g class="t" data-k="sign" transform="translate(1495,720)"><g class="a">'+hit(0,-85,190,210)+'<circle class="pulse" cy="-135" r="80" fill="url(#glow)"/>'
  '<path d="M0 10V-80" stroke="#8a5a34" stroke-width="18" stroke-linecap="round"/><path d="M-62 -105H32L70 -74L32 -43H-62Z" fill="#c48a50" stroke="#6e4424" stroke-width="7" stroke-linejoin="round"/><path d="M-36 -74H30M10 -92L32 -74L10 -56" stroke="#fff3c4" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
  f'<g transform="translate(0,-148)"><path d="{star(34,14,8)}" fill="#ffe14d" stroke="#fff8c9" stroke-width="3"/></g></g></g>')
a('</g>')
