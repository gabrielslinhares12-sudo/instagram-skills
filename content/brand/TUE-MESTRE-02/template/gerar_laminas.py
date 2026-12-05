import os
F=os.environ.get("FONTS","node_modules/@fontsource")  # npm i @fontsource/barlow-condensed
S=[
 dict(img='t1.jpg',w=['JESUS','NASCEU','MESMO EM'],r=['25 DE','DEZEMBRO?'],sub='A data parece certa, mas a Bíblia <span class="hl">não diz</span> o dia.',call=('A resposta está em','Roma, no ano 336.'),pos='60% 50%',fs=235,sw=1000,z=1),
 dict(img='t2.jpg',w=['OS','EVANGELHOS','CONTAM O','NASCIMENTO,'],r=['MAS NÃO DÃO','A DATA.'],sub='Nenhum texto do Novo Testamento informa <span class="hl">o dia nem o mês</span>.',pos='50% 50%'),
 dict(img='t3.jpg',w=['POR QUASE','300 ANOS,','OS CRISTÃOS'],r=['NEM','COMEMORAVAM.'],sub='O aniversário de Jesus <span class="hl">ainda não era festa</span> no calendário.',pos='50% 50%'),
 dict(img='t4.jpg',w=['O PRIMEIRO','REGISTRO DA','FESTA EM 25/12'],r=['É DE ROMA,','ANO 336.'],sub='Ele aparece num <span class="hl">calendário romano</span> organizado no ano 354.',pos='50% 50%',fs=180),
 dict(img='t5.jpg',w=['MAS POR QUE','JUSTAMENTE'],r=['25 DE','DEZEMBRO?'],sub='Para os romanos, era o <span class="hl">solstício de inverno</span> e a festa do Sol Invicto.',call=('Os historiadores ainda','discutem a ligação.'),pos='50% 50%'),
 dict(img='t6.jpg',w=['NO FIM,','A DATA É','SIMBÓLICA.'],r=['E CONTINUA','LINDA.'],sub='Salva pra contar na ceia e <span class="hl">manda pra quem precisa saber</span>.',pos='50% 50%',last=True),
]
for i,s in enumerate(S):
    fs=s.get('fs',200); lh=int(fs*.93)
    lines=''.join(f'<div>{t}</div>' for t in s['w'])+''.join(f'<div class="red">{t}</div>' for t in s['r'])
    dots=''.join(f'<i class="{"a" if j==i else ""}"></i>' for j in range(6))
    call=f'<div class="call"><svg width="84" height="100" viewBox="0 0 54 64"><path d="M27 4a20 20 0 0 0-11 37v9h22v-9A20 20 0 0 0 27 4z" fill="none" stroke="#ffd23f" stroke-width="3.5"/><path d="M22 30l5 6 5-6M27 36v14M18 56h18M20 61h14" stroke="#ffd23f" stroke-width="3.5" fill="none"/></svg><div><div class="ca">{s["call"][0]}</div><div class="cb">{s["call"][1]}</div></div></div>' if s.get('call') else ''
    foot=(f'<div class="dots">{dots}</div><div class="arr">@TEMUMAEXPLICACAO</div>' if s.get('last') else f'<div class="dots">{dots}<b></b></div><div class="arr">ARRASTE PARA O LADO →</div>')
    html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:BC;font-weight:800;src:url({F}/barlow-condensed/files/barlow-condensed-latin-800-normal.woff2)}}
@font-face{{font-family:BC;font-weight:600;src:url({F}/barlow-condensed/files/barlow-condensed-latin-600-normal.woff2)}}
@font-face{{font-family:BC;font-weight:700;src:url({F}/barlow-condensed/files/barlow-condensed-latin-700-normal.woff2)}}
*{{margin:0;box-sizing:border-box}}body{{width:2160px;height:2700px;overflow:hidden;font-family:BC}}
.s{{position:relative;width:2160px;height:2700px;overflow:hidden}}
.bg{{position:absolute;inset:0;width:2160px;height:2700px;object-fit:cover;object-position:{s["pos"]}}}
.shade{{position:absolute;inset:0;background:linear-gradient(90deg,rgba(22,11,4,.86) 0%,rgba(22,11,4,.7) 38%,rgba(22,11,4,.25) 58%,rgba(22,11,4,0) 72%)}}
.blk{{position:absolute;left:110px;top:0;bottom:0;width:1300px;display:flex;flex-direction:column;justify-content:center;padding-bottom:{'420' if s.get('call') else '260'}px}}
.h{{font-weight:800;font-size:{fs}px;line-height:.93;color:#fff7ea;letter-spacing:-1px;text-shadow:0 6px 24px rgba(0,0,0,.45)}}
.h .red{{color:#ff3d3d}}
.sub{{margin-top:60px;width:{s.get('sw',1050)}px;font-weight:600;font-size:88px;line-height:1.14;color:#fbefdc;text-shadow:0 3px 16px rgba(0,0,0,.7)}}
.hl{{white-space:nowrap;color:#1a120c;font-weight:700;text-shadow:none;background:#ffd23f;border-radius:14px;padding:0 14px;box-shadow:0 8px 20px rgba(0,0,0,.35)}}
.call{{position:absolute;left:110px;bottom:340px;background:#151210;border:3px solid rgba(255,210,63,.35);border-radius:32px;padding:28px 46px 30px 32px;display:flex;align-items:center;gap:28px;box-shadow:0 26px 50px rgba(0,0,0,.45)}}
.ca{{font-weight:600;font-size:68px;color:#fff;line-height:1.05}}.cb{{font-weight:700;font-size:94px;color:#ffd23f;line-height:1}}
.dots{{position:absolute;bottom:190px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:30px}}
.dots i{{width:24px;height:24px;border-radius:50%;background:rgba(255,255,255,.55);display:block}}.dots i.a{{background:#ffc51a}}
.dots b{{width:110px;height:4px;background:#fff;margin-left:34px;position:relative}}.dots b:after{{content:'';position:absolute;right:0;top:-12px;width:24px;height:24px;border-top:4px solid #fff;border-right:4px solid #fff;transform:rotate(45deg)}}
.arr{{position:absolute;bottom:92px;left:0;right:0;text-align:center;font-weight:600;font-size:48px;letter-spacing:12px;color:#fff}}
.foot{{position:absolute;left:0;right:0;bottom:0;height:460px;background:linear-gradient(rgba(22,11,4,0),rgba(22,11,4,.7) 70%)}}
</style></head><body><div class="s"><img class="bg" src="{s["img"]}"><div class="shade"></div><div class="foot"></div>
<div class="blk"><div class="h">{lines}</div><div class="sub">{s["sub"]}</div></div>{call}{foot}</div></body></html>'''
    if s.get('z'):
        html=html.replace('.bg{{','.bg{{').replace('object-position:60% 50%}','object-position:60% 50%;transform:scale(1.32);transform-origin:95% 62%}').replace('.blk{position:absolute;left:110px;top:0;bottom:0;width:1300px;','.blk{position:absolute;left:90px;top:0;bottom:0;width:1300px;').replace('margin-top:60px;width:1000px;font-weight:600;font-size:88px','margin-top:56px;width:1000px;font-weight:600;font-size:104px').replace('.call{position:absolute;left:110px;bottom:340px;','.call{position:absolute;left:90px;bottom:330px;transform:scale(1.18);transform-origin:left bottom;')
    open(f'slide{i+1}.html','w').write(html)
