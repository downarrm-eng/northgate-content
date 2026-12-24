from kit import *
import sys,math
D={}
T=lambda s,x,y,sz,c="#fff",anc="middle",fam="On",w=800:f'<text x="{x}" y="{y}" font-family="{fam}" font-weight="{w}" font-size="{sz}" fill="{c}" text-anchor="{anc}">{s}</text>'
def grad(i,*st,ang="0 0 0 1"):
    a=ang.split();return f'<defs><linearGradient id="{i}" x1="{a[0]}" y1="{a[1]}" x2="{a[2]}" y2="{a[3]}">'+"".join(f'<stop offset="{o}" stop-color="{c}"/>' for o,c in st)+'</linearGradient></defs>'
# ---------- HOLIDAYS
sc=grad("n1",(0,"#0B1B45"),(.6,"#2C4C8C"),(1,"#7C9BC9"))+'<rect width="1080" height="1080" fill="url(#n1)"/><circle cx="690" cy="430" r="58" fill="#FFF4D2"/><circle cx="690" cy="430" r="92" fill="#FFF4D2" opacity=".14"/>'
sc+='<path d="M200,760Q380,640 560,720T900,680V1100H200Z" fill="#A9C0DF"/>'+house(300,850,130,120,"#B5483C")+house(445,830,110,150,"#D79A46")+house(690,850,140,125,"#5E7FB0")+pine(615,860,230)+pine(280,900,200)+pine(845,910,250)
sc+='<path d="M200,860Q420,800 600,850T900,850V1100H200Z" fill="#fff"/><path d="M520,1000Q560,930 540,900T590,850" stroke="#D5E2F2" stroke-width="34" fill="none"/>'+plane(470,470,.75,62)+'<path d="M300,560Q380,540 432,490" stroke="#fff" stroke-width="4" stroke-dasharray="4 14" stroke-linecap="round" fill="none"/>'+snow(110,3)
def garland(cx,top,r):
    o=""
    for k in range(0,37):
        a=math.pi*(1+k/36);X=cx+(r+13)*math.cos(a);Y=top+r+(r+13)*math.sin(a)
        o+=f'<circle cx="{X:.0f}" cy="{Y:.0f}" r="25" fill="{"#1E5B4A" if k%2 else "#2B7A60"}"/>'
    for k in range(1,36,3):
        a=math.pi*(1+k/36);X=cx+(r+14)*math.cos(a);Y=top+r+(r+14)*math.sin(a)
        o+=f'<circle cx="{X:.0f}" cy="{Y:.0f}" r="11" fill="{["#D9423A","#FFD36B","#fff"][k//3%3]}"/>'
    return o
D["w3_03"]=page("#7A1722",snow(60,8)+arch(540,330,600,670,sc)+garland(540,330,300)+'<path d="M0,1000Q270,950 540,985T1080,975V1080H0Z" fill="#fff"/>','<h1 class="y a" style="left:0;right:0;top:62px;text-align:center;font-size:104px">Merry Christmas</h1><div class="a" style="left:0;right:0;top:214px;text-align:center;font-size:36px;color:#FFD9A8">to everyone working far from home</div>',("navy","left:476px;bottom:12px;width:112px"))
# eve: window + phone
w='<rect x="150" y="120" width="780" height="560" rx="10" fill="#6B3F2A"/><rect x="180" y="150" width="720" height="500" fill="#14264F"/><path d="M180,560Q380,500 560,545T900,520V650H180Z" fill="#DCE8F6"/>'+pine(300,580,210)+pine(790,590,250)+house(500,585,130,100,"#B5483C")+'<g clip-path="url(#wn)">'+snow(150,5,700)+'</g><defs><clipPath id="wn"><rect x="180" y="150" width="720" height="500"/></clipPath></defs><rect x="528" y="150" width="24" height="500" fill="#6B3F2A"/><rect x="180" y="385" width="720" height="20" fill="#6B3F2A"/><rect x="90" y="680" width="900" height="46" rx="8" fill="#8A5437"/>'
w+='<circle cx="250" cy="560" r="120" fill="#FFCF6B" opacity=".18"/><rect x="224" y="590" width="52" height="92" rx="6" fill="#F3EFE6"/><path d="M250,520Q276,560 250,586Q224,560 250,520Z" fill="#FFB52E"/><path d="M700,612H800V660Q800,684 776,684H724Q700,684 700,660Z" fill="#C73E3A"/><path d="M800,626Q836,626 832,650T800,664" stroke="#C73E3A" stroke-width="12" fill="none"/><path d="M730,596Q718,574 734,556M768,596Q756,574 772,556" stroke="#fff" stroke-width="6" opacity=".6" fill="none" stroke-linecap="round"/>'
w+='<g transform="rotate(-4 520 520)"><rect x="410" y="330" width="220" height="352" rx="30" fill="#0A1020"/><clipPath id="ph"><rect x="422" y="344" width="196" height="324" rx="20"/></clipPath><g clip-path="url(#ph)"><rect x="422" y="344" width="196" height="324" fill="#F0B65A"/>'+person(478,520,.5,"#8C2F4B",hair="#2A1D1A")+person(562,512,.52,"#2F6B5B",hair="#8d8d8d",beard=True)+'<circle cx="520" cy="640" r="17" fill="#E1413B"/></g></g>'
D["w3_29"]=page("#3B1E2B",w,'<h1 class="y a" style="left:90px;top:772px;width:760px;font-size:92px">Home is one call away</h1><div class="a" style="left:92px;top:985px;font-size:32px;color:#F4C99A">Christmas Eve, 24 December</div>')
# NY
R=random.Random(4);fw=""
for x,y,r,c in((170,150,120,"#FFD36B"),(910,150,125,"#FF7A59"),(540,110,85,"#8FD3FF"),(70,430,60,"#FF9CC2")):
    for k in range(18):
        a=k*math.pi/9;fw+=f'<path d="M{x+r*.3*math.cos(a):.0f},{y+r*.3*math.sin(a):.0f}L{x+r*math.cos(a):.0f},{y+r*math.sin(a):.0f}" stroke="{c}" stroke-width="6" stroke-linecap="round"/><circle cx="{x+r*1.14*math.cos(a):.0f}" cy="{y+r*1.14*math.sin(a):.0f}" r="5" fill="{c}"/>'
sky=""
for i,(x,h) in enumerate(((0,150),(90,230),(170,170),(270,280),(360,190),(450,240),(560,160),(640,300),(740,200),(830,260),(930,180),(1010,240))):
    sky+=f'<rect x="{x}" y="{930-h}" width="98" height="{h+160}" fill="#08142C"/>'+"".join(f'<rect x="{x+16+c*24}" y="{950-h+q*36}" width="12" height="16" fill="#FFD36B" opacity="{R.choice([.15,.9,.9])}"/>' for c in range(3) for q in range(h//40))
D["w3_16"]=page("#12275A",fw+sky+'<path d="M-20,760Q330,860 640,640T1010,330" stroke="#fff" stroke-width="5" stroke-dasharray="4 16" stroke-linecap="round" fill="none"/>'+plane(1000,340,1.15,40,"#fff"),f'<h1 class="y a" style="left:0;right:0;top:330px;text-align:center;font-size:400px;color:{GOLD};text-shadow:0 10px 0 #0A1838">2027</h1><div class="a y" style="left:0;right:0;top:248px;text-align:center;font-size:84px;font-family:Yes">Happy New Year</div>',("gold","left:466px;bottom:40px;width:148px"))
# Orthodox
def church(x,y,s):
    o=f'<g transform="translate({x},{y}) scale({s})"><rect x="-150" y="-190" width="300" height="190" fill="#F7F2E8"/><rect x="70" y="-190" width="80" height="190" fill="#D9D3CB"/><rect x="-160" y="-206" width="320" height="20" fill="#fff"/><path d="M-34,0V-80A34,34 0 0 1 34,-80V0Z" fill="#6B3F2A"/>'
    for X,q in((-104,.7),(104,.7),(0,1.15)):
        o+=f'<g transform="translate({X},-200) scale({q})"><rect x="-32" y="-70" width="64" height="72" fill="#F7F2E8"/><rect x="-7" y="-54" width="14" height="38" rx="7" fill="#FFC95A"/><path d="M0,-190C10,-160 56,-140 46,-100C42,-84 34,-74 30,-68H-30C-34,-74 -42,-84 -46,-100C-56,-140 -10,-160 0,-190Z" fill="{GOLD}"/><path d="M8,-172C24,-150 56,-138 46,-100C42,-84 34,-74 30,-68H8C30,-100 24,-140 8,-172Z" fill="#B58B35"/><path d="M0,-232V-184M-14,-216H14M-9,-200L9,-194" stroke="{GOLD}" stroke-width="6"/></g>'
    return o+'</g>'
sc=grad("o1",(0,"#3B3F86"),(.55,"#E58A7B"),(1,"#FFD9A0"))+'<rect width="1080" height="1080" fill="url(#o1)"/><path d="M150,800Q400,690 640,770T950,740V1100H150Z" fill="#C9B8DC"/>'+church(540,890,1.02)+pine(300,930,270,"#2A5C66","#214A54")+pine(800,940,300,"#2A5C66","#214A54")+'<path d="M150,890Q400,850 600,890T950,880V1100H150Z" fill="#fff"/>'+snow(80,12)
D["w3_30"]=page("#22305F",snow(40,2)+arch(540,320,620,690,sc,"b")+'<path d="M0,1010Q270,960 540,995T1080,985V1080H0Z" fill="#fff"/>','<div class="a" style="left:0;right:0;top:54px;text-align:center;font-size:36px;color:#F6C9B4">7 January, Belarus and Serbia</div><h1 class="y a" style="left:0;right:0;top:112px;text-align:center;font-size:92px">Orthodox Christmas</h1>',("navy","left:484px;bottom:8px;width:100px"))
# Kites
def kite(x,y,s,r,c1,c2):
    return f'<g transform="translate({x},{y}) rotate({r}) scale({s})"><path d="M0,-100L80,0L0,110L-80,0Z" fill="{c1}"/><path d="M0,-100L80,0H0Z M0,110L-80,0H0Z" fill="{c2}"/><path d="M0,-100V110M-80,0Q0,-46 80,0" stroke="#2A1D1A" stroke-width="4" fill="none"/><path d="M0,110L-22,146H22Z" fill="{c1}"/></g>'
k='<circle cx="540" cy="1010" r="330" fill="#FFC93C"/><circle cx="540" cy="1010" r="420" fill="#FFC93C" opacity=".35"/>'
for a in((454,892,250,520),(530,930,520,430),(565,930,800,560),(684,892,930,390)):k+=f'<path d="M{a[0]},{a[1]}Q{(a[0]+a[2])/2+60},{(a[1]+a[3])/2+60} {a[2]},{a[3]}" stroke="#fff" stroke-width="3" fill="none"/>'
k+=kite(250,450,1.15,-22,"#D9315B","#FFD36B")+kite(525,400,.8,10,"#1F6FB5","#fff")+kite(800,490,1.3,24,"#2B8A5F","#FFB52E")+kite(945,340,.6,30,"#7A3E9D","#FFD36B")
k+='<path d="M0,960H120V900H230V970H330V920H450V985H600V915H720V960H850V890H960V950H1080V1080H0Z" fill="#7A1F3D"/>'
for x in(420,540,650):k+=f'<circle cx="{x}" cy="900" r="20" fill="#4A1026"/><path d="M{x-24},985V940Q{x},910 {x+24},940V985Z" fill="#4A1026"/><path d="M{x+14},936L{x+34},892" stroke="#4A1026" stroke-width="12" stroke-linecap="round"/>'
D["w3_31"]=page("#F26B3A",k,'<h1 class="y a" style="left:60px;right:60px;top:56px;text-align:center;font-size:88px">Happy Makar Sankranti and Pongal</h1>',("gold","right:44px;bottom:26px;width:116px"))
# ---------- NEWS
NT=lambda c="#E1322B":f'<div class="tag" style="left:64px;top:60px;background:{c};color:#fff">News</div>'
v='<g transform="translate(560,640) rotate(-7)"><rect x="-400" y="-190" width="800" height="400" rx="22" fill="#FFF7E6"/><rect x="-400" y="-190" width="800" height="78" rx="22" fill="#FF9933"/><rect x="-400" y="-134" width="800" height="22" fill="#FF9933"/><rect x="-366" y="-84" width="190" height="230" rx="8" fill="#E8D7B8"/><g transform="translate(-271,40) scale(.62)">'+person(0,0,1,"#1F3FA8")+'</g>'+T("TRADE DEAL",-366,-140,42,"#5b2b00","start")+"".join(f'<rect x="-140" y="{Y}" width="{W}" height="20" rx="10" fill="#D9C7A4"/>' for Y,W in((-74,420),(-30,320),(14,460),(58,260)))+T("INDIA &lt;&lt; EU &lt;&lt; 16 DEC 2026",-140,186,30,"#6d5a3a","start",w=600)+'<g transform="translate(150,40) rotate(-10)"><rect x="-260" y="-62" width="520" height="124" rx="12" fill="none" stroke="#D11F2C" stroke-width="12"/>'+T("NOT A WORK VISA",0,20,54,"#D11F2C")+'</g></g>'
D["w3_01"]=page("#123A9C",f'<g opacity=".95">{"".join(f"""<path transform="translate({895+110*math.cos(i*math.pi/6):.0f},{170+110*math.sin(i*math.pi/6):.0f}) scale(.9)" d="M0,-16L4,-5H16L6,2L10,14L0,7L-10,14L-6,2L-16,-5H-4Z" fill="#FFD42A"/>""" for i in range(12))}</g>'+v,NT()+'<h1 class="a" style="left:64px;top:140px;width:700px;font-size:78px">India and the EU signed a deal</h1><div class="a" style="left:64px;top:948px;width:720px;font-size:33px;line-height:1.3">For factory, farm and construction jobs you still need an employer, a permit and a visa.</div>',("gold","right:60px;bottom:50px;width:120px"))
pp=""
for r in range(5):
    for c in range(12):
        n=r*12+c;X=88+c*80;Y=560+r*76;col="#FFC93C" if n%4==1 else "#0F7A4D" if n%5==2 else "#C8313E"
        pp+=f'<circle cx="{X}" cy="{Y}" r="19" fill="{SKIN if n%3 else "#D9A27A"}"/><path d="M{X-30},{Y+52}Q{X-30},{Y+24} {X},{Y+24}T{X+30},{Y+52}Z" fill="{col}"/><path d="M{X-22},{Y-4}A22,22 0 0 1 {X+22},{Y-4}Z" fill="#FFDB72"/>'
D["w3_09"]=page("#F6F1E4",pp,NT("#C8313E")+f'<h1 class="a" style="left:60px;top:132px;font-size:236px;color:#C8313E;letter-spacing:-.04em">30,365</h1><div class="a" style="left:66px;top:372px;width:800px;font-size:42px;line-height:1.22;color:{NAVY}"><b>foreign workers hired in Belarus</b><br>in the first half of 2026, almost 43% more than a year before</div>',("navy","right:60px;top:56px;width:120px"),NAVY)
cal=""
for i,(dn,m,t1,t2,c) in enumerate((("12","JAN","Seasonal","farm work","#2F8F4E"),("9","FEB","Seasonal","tourism","#E8792B"),("16","FEB","Non-seasonal","jobs","#C62B35"))):
    X=64+i*326;cal+=f'<rect x="{X+8}" y="{480}" width="300" height="350" rx="24" fill="rgba(0,0,0,.18)"/><rect x="{X}" y="470" width="300" height="350" rx="24" fill="#fff"/><path d="M{X},556V494A24,24 0 0 1 {X+24},470H{X+276}A24,24 0 0 1 {X+300},494V556Z" fill="{c}"/>'+T(m,X+150,532,46)+T(dn,X+150,716,170,NAVY,fam="Arc",w=850)+T(t1,X+150,762,30,NAVY,w=700)+T(t2,X+150,798,30,NAVY,w=700)+"".join(f'<rect x="{X+q}" y="446" width="14" height="52" rx="7" fill="#3a3a3a"/>' for q in(70,216))
D["w3_23"]=page("#0E6B4F",cal,NT()+'<h1 class="a" style="left:64px;top:136px;width:940px;font-size:92px">Italy: 165,850 work entries for 2027</h1><div class="a" style="left:64px;top:350px;font-size:38px;color:#CDEBD8">Dates when employers apply</div><div class="a" style="left:64px;top:876px;width:740px;font-size:36px;line-height:1.3"><b>The employer applies, not you.</b> Nobody can sell you a place on the list.</div>')
