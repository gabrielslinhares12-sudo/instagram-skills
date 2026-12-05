import subprocess,sys
LF=sys.argv[1] if len(sys.argv)>1 else 'walter-turncoat/files/walter-turncoat-latin-400-normal.woff2'
ONLY=sys.argv[2] if len(sys.argv)>2 else ''
import os
F=os.environ.get("FONTS","node_modules/@fontsource/")  # npm i @fontsource/kalam @fontsource/mr-dafoe @fontsource/barlow-condensed
FONTS=(f'@font-face{{font-family:PH;src:url({F}{LF})}}@font-face{{font-family:SG;src:url({F}mr-dafoe/files/mr-dafoe-latin-400-normal.woff2)}}@font-face{{font-family:BC;font-weight:800;src:url({F}barlow-condensed/files/barlow-condensed-latin-800-normal.woff2)}}@font-face{{font-family:BC;font-weight:600;src:url({F}barlow-condensed/files/barlow-condensed-latin-600-normal.woff2)}}')
# text, center x%,y% , tail tip %
P=[('UM PRESENTE<br>SEM REMETENTE?<br><b>ISSO É UM CASO!</b>',(44,20),(60,34),'s'),
   ('HUMM...<br>TODOS SÃO<br><b>SUSPEITOS.</b>',(28,16),(50,30),'t'),
   ('UMA LÂMPADA?!<br><b>QUEM ME CONHECE<br>TÃO BEM?</b>',(30,14),(60,28),'s'),
   ('...EU ME<br>TIREI.',(32,17),(56,32),'s')]
JS=r'''
let sd=7;const rnd=()=>{sd=(sd*9301+49297)%233280;return sd/233280;};
document.querySelectorAll('.tx').forEach(t=>{const walk=n=>{[...n.childNodes].forEach(c=>{if(c.nodeType==3){const f=document.createDocumentFragment();[...c.textContent].forEach(ch=>{const sp=document.createElement('span');sp.textContent=ch;sp.style.display='inline-block';if(ch!=' ')sp.style.transform=`rotate(${(rnd()-.5)*6}deg) translateY(${(rnd()-.5)*0.06}em) scale(${0.95+rnd()*0.1})`;else sp.style.width='0.28em';f.appendChild(sp)});c.replaceWith(f)}else if(c.nodeName!='BR')walk(c)})};walk(t)});

function bumps(cx,cy,rx,ry){let n=14,d='';for(let i=0;i<n;i++){let a0=i/n*Math.PI*2,a1=(i+1)/n*Math.PI*2,am=(a0+a1)/2;let p0=[cx+Math.cos(a0)*rx,cy+Math.sin(a0)*ry],p1=[cx+Math.cos(a1)*rx,cy+Math.sin(a1)*ry],c=[cx+Math.cos(am)*rx*1.16,cy+Math.sin(am)*ry*1.16];d+=(i?'':'M'+p0.join(','))+' Q'+c.join(',')+' '+p1.join(',');}return d+'Z';}
function wob(cx,cy,rx,ry,seed){let p=[];let n=72;for(let i=0;i<=n;i++){let a=i/n*Math.PI*2;let k=1+0.018*Math.sin(a*3+seed)+0.012*Math.sin(a*7+seed*2);p.push([cx+Math.cos(a)*rx*k,cy+Math.sin(a)*ry*k]);}
return 'M'+p.map(q=>q[0].toFixed(1)+','+q[1].toFixed(1)).join(' L')+'Z';}
document.querySelectorAll('.pn').forEach((pn,idx)=>{const W=pn.clientWidth;const svg=pn.querySelector('svg.b');const t=pn.querySelector('.tx');
const r=t.getBoundingClientRect(),pr=pn.getBoundingClientRect();const cx=r.left-pr.left+r.width/2-pn.clientLeft,cy=r.top-pr.top+r.height/2-pn.clientTop;
const rx=r.width*0.58+W*0.03,ry=r.height*0.6+W*0.035;const tx=+pn.dataset.tx*W/100,ty=+pn.dataset.ty*W/100;
const ang=Math.atan2(ty-cy,tx-cx);const bx=cx+Math.cos(ang)*rx*0.8,by=cy+Math.sin(ang)*ry*0.8;const nx=-Math.sin(ang),ny=Math.cos(ang);const w=Math.min(rx,ry)*0.22;
const sw=W*0.0055;const tail=`M${bx+nx*w},${by+ny*w} Q${(bx+tx)/2+nx*w*0.2},${(by+ty)/2+ny*w*0.2} ${tx},${ty} Q${(bx+tx)/2-nx*w*0.6},${(by+ty)/2-ny*w*0.6} ${bx-nx*w},${by-ny*w}`;
const think=pn.dataset.k=='t';const el=think?bumps(cx,cy,rx,ry):wob(cx,cy,rx,ry,idx+1);
svg.innerHTML=think?`<path d="${el}" fill="#fffdf6" stroke="#1d1510" stroke-width="${sw}"/>`+[0.35,0.6,0.8].map((k,j)=>`<circle cx="${bx+(tx-bx)*k}" cy="${by+(ty-by)*k}" r="${w*(0.55-j*0.15)}" fill="#fffdf6" stroke="#1d1510" stroke-width="${sw}"/>`).join(''):`<path d="${tail}" fill="#fffdf6" stroke="#1d1510" stroke-width="${sw}" stroke-linejoin="round" stroke-linecap="round"/>
<path d="${el}" fill="#fffdf6" stroke="#1d1510" stroke-width="${sw}" stroke-linejoin="round"/>
<path d="${tail}" fill="#fffdf6" stroke="none" transform="translate(0,0)"/>
<path d="${el}" fill="none" stroke="#1d1510" stroke-width="${sw}" stroke-dasharray="0" opacity="0"/>`;
// redraw outline except tail base: draw ellipse outline again clipped by tail mask
});'''
def panel(i,S,title=False,sig=False):
    t,(cx,cy),(tx,ty),kind=P[i]; f=S*0.03
    cap=(f'<div class="ttl" style="font-size:{S*0.042}px">O AMIGO SECRETO<br><span>DO DETETIVE</span></div>' if title else '')+(f'<div class="fx" style="font-size:{S*0.075}px">RASG!</div>' if i==2 else '')
    sg=f'<div class="sig2" style="font-size:{S*0.11}px">Lúmino<svg viewBox="0 0 200 30" class="fl"><path d="M5,18 C50,4 120,26 195,8 M150,22 C165,14 180,14 192,20" fill="none" stroke="#1d1510" stroke-width="3" stroke-linecap="round"/></svg></div>' if sig else ''
    return f'''<div class="pn" data-tx="{tx}" data-ty="{ty}" data-k="{kind}" style="width:{S}px;height:{S}px;border-width:{S*0.012}px"><img src="h3/{i+1}.jpg">
<svg class="b" width="100%" height="100%"></svg><div class="tx" style="left:{cx}%;top:{cy}%;font-size:{f}px">{t}</div>{cap}{sg}</div>'''
CSS=f'''{FONTS}*{{margin:0;box-sizing:border-box}}body{{width:2160px;height:2160px;overflow:hidden;background:#f6ecd6}}
.pn{{position:relative;overflow:hidden;border:solid #1d1510;background:#fff}}.pn img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
svg.b{{position:absolute;inset:0;z-index:2}}
.tx{{filter:url(#rough);position:absolute;z-index:3;transform:translate(-50%,-50%);white-space:nowrap;text-align:center;font-family:PH;line-height:1.02;color:#1d1510;letter-spacing:.02em}}.tx b{{font-weight:400;color:#c8161d;font-size:1.12em}}
.ttl{{position:absolute;z-index:4;left:4%;top:3%;font-family:PH;color:#fffdf6;line-height:.95;-webkit-text-stroke:.07em #1d1510;paint-order:stroke fill;transform:rotate(-3deg);text-shadow:.06em .06em 0 #1d1510}}.ttl span{{color:#ffd23f}}.fx{{position:absolute;z-index:4;left:66%;top:58%;font-family:PH;color:#ffd23f;-webkit-text-stroke:.08em #1d1510;paint-order:stroke fill;transform:rotate(-14deg);text-shadow:.07em .07em 0 #c8161d}}.cap{{position:absolute;z-index:4;left:0;top:0;background:#ffd23f;border:solid #1d1510;border-left:0;border-top:0;font-family:BC;font-weight:800;color:#1d1510}}.cap span{{color:#c8161d}}
.sig2{{position:absolute;z-index:4;right:4%;bottom:3%;font-family:SG;color:#1d1510;line-height:1;text-align:right;transform:rotate(-6deg);text-shadow:0 0 10px #fffdf6,0 0 4px #fffdf6,0 0 2px #fffdf6}}.sig2 .fl{{display:block;width:3.2em;height:.5em;margin:-.12em 0 0 auto}}.sig2 small{{display:block;font-family:PH;font-size:.32em;margin-top:.05em;letter-spacing:.08em}}.sig{{position:absolute;z-index:4;right:0;bottom:0;font-family:PH;color:#1d1510;background:#fffdf6;border-top:4px solid #1d1510;border-left:4px solid #1d1510;padding:2px 14px}}
.cue{{position:absolute;z-index:5;left:50%;bottom:28px;transform:translateX(-50%);display:flex;align-items:center;gap:14px;background:rgba(29,21,16,.55);padding:12px 26px;border-radius:40px}}
.cue i{{width:16px;height:16px;border-radius:50%;background:rgba(255,255,255,.6);display:block}}.cue i.a{{background:#ffc51a}}
.cue span{{font-family:BC;font-weight:600;font-size:32px;letter-spacing:6px;color:#fff;margin-left:10px}}'''
def page(body,extra=''):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}{extra}</style></head><body><svg width=0 height=0 style=position:absolute><filter id=rough><feTurbulence type=fractalNoise baseFrequency=0.06 numOctaves=2 seed=3 result=n /><feDisplacementMap in=SourceGraphic in2=n scale=3 xChannelSelector=R yChannelSelector=G /></filter></svg>{body}<script>document.fonts.ready.then(()=>{{{JS}}})</script></body></html>'
for i in ([] if ONLY else range(4)):
    cue='<div class="cue">'+''.join(f'<i class="{"a" if j==i else ""}"></i>' for j in range(5))+'<span>ARRASTE →</span></div>'
    open(f'm{i+1}.html','w').write(page(panel(i,2160,title=(i==0))+cue)); subprocess.run(['node','shot.mjs',f'm{i+1}.html',f'mb{i+1}.jpg'],check=True)
S=1050
OUT=('mb5'+ONLY);open('m5.html','w').write(page(f'<div class="g">{panel(0,S,True)}{panel(1,S)}{panel(2,S)}{panel(3,S,sig=True)}</div>','.g{position:absolute;inset:20px;display:grid;grid-template-columns:1fr 1fr;gap:20px}'))
subprocess.run(['node','shot.mjs','m5.html',OUT+'.jpg'],check=True)
from PIL import Image
for i in ([] if ONLY else range(1,6)): Image.open(f'mb{i}.jpg').convert('RGB').resize((1080,1080),Image.LANCZOS).save(f'tira-{i:02d}.jpg',quality=93)
