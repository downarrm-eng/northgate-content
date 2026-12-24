import random,math
NAVY="#0C1E3A";GOLD="#D6AF54";SKIN="#A8693F"
CSS="""
@font-face{font-family:Arc;src:url(node_modules/@fontsource-variable/archivo/files/archivo-latin-standard-normal.woff2);font-weight:100 900;font-stretch:62% 125%}
@font-face{font-family:On;src:url(node_modules/@fontsource-variable/onest/files/onest-latin-wght-normal.woff2);font-weight:100 900}
@font-face{font-family:Yes;src:url(node_modules/@fontsource/yeseva-one/files/yeseva-one-latin-400-normal.woff2)}
*{box-sizing:border-box;margin:0}body{width:1080px;height:1080px;overflow:hidden;position:relative;font-family:On;font-weight:500}
svg.bg{position:absolute;inset:0}.a{position:absolute}
h1{font-family:Arc;font-weight:850;font-stretch:108%;line-height:.96;letter-spacing:-.02em;text-wrap:balance}
.y{font-family:Yes;font-weight:400;letter-spacing:0;line-height:1.02}
.logo{position:absolute;width:128px}.tag{position:absolute;font:800 26px On;padding:10px 20px;border-radius:8px}
b{font-weight:800}
"""
def page(bg,svg,html,logo=("gold","right:60px;bottom:54px"),color="#fff"):
    l=f'<img class="logo" src="logo_{logo[0]}.png" style="{logo[1]}">' if logo else ''
    return f'<!doctype html><meta charset=utf-8><style>{CSS}</style><body style="background:{bg};color:{color}"><svg class="bg" width="1080" height="1080" viewBox="0 0 1080 1080">{svg}</svg>{html}{l}'
def plane(x,y,s=1,r=45,c=GOLD):
    return f'<path transform="translate({x},{y}) rotate({r}) scale({s})" fill="{c}" d="M0,-50C6,-50 8,-40 8,-28L8,-12L50,14L50,24L8,12L6,34L20,44L20,50L0,45L-20,50L-20,44L-6,34L-8,12L-50,24L-50,14L-8,-12L-8,-28C-8,-40 -6,-50 0,-50Z"/>'
def snow(n,seed=1,y1=1080,c="#fff"):
    R=random.Random(seed)
    return "".join(f'<circle cx="{R.random()*1080:.0f}" cy="{R.random()*y1:.0f}" r="{R.choice([2,3,3,5,7])}" fill="{c}" opacity="{R.uniform(.35,.95):.2f}"/>' for _ in range(n))
def pine(x,y,h,c="#1E5B4A",d="#174838",snowy=True):
    w=h*.56;o=f'<rect x="{x-h*.04}" y="{y-h*.1}" width="{h*.08}" height="{h*.1}" fill="#5B3A29"/>'
    for i,(t,b,k) in enumerate(((0,.42,.55),(.24,.68,.8),(.48,.92,1))):
        a=w*k/2; Y0=y-h+h*t; Y1=y-h+h*b
        o+=f'<path d="M{x},{Y0}L{x+a},{Y1}Q{x},{Y1+h*.05} {x-a},{Y1}Z" fill="{c}"/><path d="M{x},{Y0}L{x+a},{Y1}Q{x+a*.4},{Y1+h*.03} {x},{Y1+h*.025}Z" fill="{d}"/>'
        if snowy:o+=f'<path d="M{x},{Y0}L{x+a*.42},{Y0+(Y1-Y0)*.42}Q{x+a*.2},{Y0+(Y1-Y0)*.36} {x+a*.08},{Y0+(Y1-Y0)*.5}Q{x-a*.12},{Y0+(Y1-Y0)*.34} {x-a*.42},{Y0+(Y1-Y0)*.42}Z" fill="#fff"/>'
    return o
def house(x,y,w,h,c,roof="#fff",win="#FFD36B",cols=2,rows=2,dark="rgba(0,0,0,.16)"):
    o=f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="{c}"/><rect x="{x+w*.72}" y="{y-h}" width="{w*.28}" height="{h}" fill="{dark}"/><path d="M{x-12},{y-h+4}L{x+w/2},{y-h-w*.52}L{x+w+12},{y-h+4}Z" fill="{roof}"/><path d="M{x+w/2},{y-h-w*.52}L{x+w+12},{y-h+4}L{x+w*.62},{y-h+4}Z" fill="#C9D8EA"/>'
    cw=w/(cols*2+1);ch=h/(rows*2+1)
    for i in range(cols):
        for j in range(rows):o+=f'<rect x="{x+cw*(1+2*i)}" y="{y-h+ch*(1+2*j)}" width="{cw}" height="{ch*1.15}" rx="3" fill="{win}"/>'
    return o
def arch(cx,top,w,h,scene,idn="a",frame=GOLD,t=26):
    r=w/2
    p=lambda k:f'M{cx-r-k},{top+h}V{top+r}A{r+k},{r+k} 0 0 1 {cx+r+k},{top+r}V{top+h}Z'
    q=t+2
    cap="".join(f'<rect x="{X-10}" y="{top+r-6}" width="{t+20}" height="26" fill="{frame}"/><rect x="{X-14}" y="{top+h-20}" width="{t+28}" height="26" fill="{frame}"/>' for X in(cx-r-t,cx+r))
    return f'<defs><clipPath id="{idn}"><path d="{p(0)}"/></clipPath></defs><path d="{p(t)}" fill="{frame}"/><g clip-path="url(#{idn})">{scene}</g>{cap}'
def person(x,y,s=1,jacket="#E8792B",skin=SKIN,hair="#1B1412",hat=None,beard=False,scarf=None,mood="smile",vest=None):
    o=f'<g transform="translate({x},{y}) scale({s})">'
    o+=f'<path d="M-150,250C-150,120 -90,92 -40,84L40,84C90,92 150,120 150,250Z" fill="{jacket}"/><path d="M60,88C110,100 150,130 150,250L96,250C100,180 90,120 60,88Z" fill="rgba(0,0,0,.14)"/>'
    if vest:o+=f'<path d="M-96,106L-52,88L-20,250L-110,250Z M96,106L52,88L20,250L110,250Z" fill="{vest}"/><path d="M-112,186L-34,186L-30,206L-112,206Z M112,186L34,186L30,206L112,206Z" fill="#F4F1DE"/>'
    o+=f'<path d="M-30,40H30V88Q0,120 -30,88Z" fill="{skin}"/><path d="M-30,62Q0,86 30,58V74Q0,100 -30,78Z" fill="rgba(60,20,0,.28)"/>'
    o+=f'<circle cx="-63" cy="-8" r="13" fill="{skin}"/><circle cx="63" cy="-8" r="13" fill="{skin}"/><path d="M-62,-50C-62,-100 62,-100 62,-50V0C62,46 30,72 0,72C-30,72 -62,46 -62,0Z" fill="{skin}"/>'
    if beard:o+=f'<path d="M-62,-6C-58,18 -40,14 -26,20Q0,12 26,20C40,14 58,18 62,-6V4C62,50 30,78 0,78C-30,78 -62,50 -62,4Z" fill="{hair}"/>'
    o+=f'<path d="M-66,-30C-74,-96 -34,-122 6,-116C52,-116 78,-84 66,-30C58,-46 52,-62 40,-66C10,-56 -30,-58 -48,-68C-56,-56 -60,-44 -66,-30Z" fill="{hair}"/>'
    o+='<path d="M-38,-30Q-26,-38 -13,-31M13,-31Q26,-38 38,-30" stroke="#1B1412" stroke-width="7" fill="none" stroke-linecap="round"/><circle cx="-25" cy="-12" r="6.5" fill="#1B1412"/><circle cx="25" cy="-12" r="6.5" fill="#1B1412"/><path d="M0,-8L-6,12H5" stroke="rgba(70,25,0,.5)" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    o+={'smile':'<path d="M-22,28Q0,52 22,28Q0,36 -22,28Z" fill="#fff"/>','cold':'<path d="M-18,38L-9,30L0,38L9,30L18,38" stroke="#fff" stroke-width="6" fill="none" stroke-linejoin="round"/>'}[mood]
    if hat=="helmet":o+='<path d="M-76,-52C-76,-140 76,-140 76,-52Z" fill="#FFC93C"/><path d="M20,-117C60,-108 76,-84 76,-52H44C46,-80 38,-104 20,-117Z" fill="#E5A91E"/><rect x="-14" y="-124" width="28" height="60" rx="10" fill="#FFDB72"/><rect x="-92" y="-60" width="184" height="18" rx="9" fill="#FFDB72"/>'
    if hat=="wool":o+='<path d="M-74,-44C-80,-146 80,-146 74,-44Z" fill="#C73E3A"/><rect x="-82" y="-66" width="164" height="36" rx="16" fill="#F3EFE6"/><circle cx="0" cy="-128" r="22" fill="#F3EFE6"/>'
    if scarf:o+=f'<path d="M-72,54Q0,104 72,54L78,92Q0,140 -78,92Z" fill="{scarf}"/><path d="M34,96L70,88L84,190L46,196Z" fill="{scarf}"/>'
    return o+'</g>'
