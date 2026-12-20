import json,re
from pathlib import Path
D=Path('pautas/2026-12-21/v1'); V='pautas/2026-12-20/v1'
est=lambda f: re.search(r'<style>(.*?)</style>',open(V+f).read(),re.S).group(1)
pg=lambda css,b: f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><link rel="stylesheet" href="marca/reel.css"><style>{css}</style></head><body>{b}</body></html>'
# ---------- p1 story
css=est('/p1/story.html')+'''
 .ex{padding-left:30px}.ex:before{display:none}
 .m{grid-template-columns:1fr 150px 250px}
 .moe{position:absolute;right:-190px;top:540px;width:460px;height:460px;border:36px solid rgba(30,39,46,.12);border-radius:50%}
 .m.f{color:var(--blue)}.m.f span:last-child{color:var(--blue);font-weight:600}
'''
ms=[('Notas de R$ 50',4,1),('Notas de R$ 10',5,1),('Moedas de R$ 1',3,3)]
assert 50*1+10*1+1*3==100-37==63 and min(t//u for _,t,u in ms)==1
li=''.join(f'<div class="m {"f" if t//u==1 else ""}"><span>{a}</span><b>{t}</b><span>troco usa {u}</span></div>' for a,t,u in ms)
P=lambda L: ''.join(f'<div class="p"><span class="n">{i}</span><span>{t}</span></div>' for i,t in enumerate(L,1))
(D/'p1/story.html').write_text(pg(css,f'''
<section class="cena blue"><div class="moe livre"></div><div class="camera">
<img class="logo" src="marca/logos/mentor-logo-sobre-azul.svg" style="height:64px;align-self:flex-start">
<div><div class="q" style="font-size:108px">Dia 24 vem aí. Tenho troco?</div></div>
<div><div class="ex"><div class="tt"><span>Venda de R$ 37, nota de R$ 100</span><small>exemplo</small></div>{li}
<div class="tt2"><span>Dá troco para só</span><b>1 cliente</b></div></div>
<div class="ps" style="margin-top:24px">{P(["Conto hoje as moedas e as notas baixas","Separo o troco de cada dia até o dia 24","Busco o que falta até quarta, dia 23"])}</div></div>
<div class="resp"><div class="p1">Responda este story com</div><div class="k">TROCO</div><div class="s">e eu te mando a planilha do troco do caixa.</div><div class="c">Hoje, 12h15, no feed: dispensar antes do fim do contrato.</div></div>
</div></section>'''))
# ---------- p2
base=est('/p2/s2.html')+'''
.lin{margin-top:40px}.lin .tr{display:grid;grid-template-columns:26fr 30fr;gap:10px;height:120px}
.lin .tr div{position:relative;border-radius:18px;overflow:hidden;background:rgba(245,246,250,.10)}.lin .tr i{position:absolute;inset:0;border-radius:18px;background:#5D6A75}.lin .tr .k i{background:var(--cyan)}
.lin .lb{display:grid;grid-template-columns:26fr 30fr;gap:10px;font-size:36px;font-weight:600;margin-top:12px}.lin .lb .k{color:var(--cyan)}
.lin .lb small{display:block;font:400 30px "Geist";color:#A3AFB8;margin-top:4px}
.et2{margin-top:30px;display:flex;flex-direction:column;gap:14px}.et2 .l{display:flex;justify-content:space-between;align-items:baseline;font-size:46px;font-weight:600}.et2 .l b{font:600 50px "Geist Mono",monospace;white-space:nowrap}.et2 .l.k b{font:800 120px "Saira";line-height:.9;color:var(--cyan)}
.dia .b small{display:block;font-size:34px;font-weight:400;color:#5B6670;margin-top:8px;line-height:1.25}
@media (min-height:1500px){.et2 .l.k b{font-size:104px}.dia .b b{font-size:88px}.dia .b small{font-size:32px}}
'''
doc=lambda b: pg(base,b)
def logo(v,i): return f'<img class="logo" src="marca/logos/mentor-logo-{v}.svg" data-in="{i}" style="align-self:flex-start">'
from datetime import date
fim,saida,ini=date(2027,1,25),date(2026,12,26),date(2026,12,1)
assert (fim-saida).days==30 and (saida-ini).days+1==26 and 2000*30/30/2==1000
F2='Exemplo: salário de R$ 2.000. Fonte: CLT, arts. 479 e 481.'
F3='Fonte: Decreto 99.684/1990, arts. 9º e 14; CLT, art. 477, § 6º.'
def s2(first,dur,tr):
    o=-0.6 if first else 0.2
    return f'''<section class="cena night" data-dur="{dur}" {tr} data-camera="desliza"><div class="big livre" style="right:-60px;top:980px;font-size:560px" data-flutua>½</div><div class="camera" style="justify-content:space-between">{logo("escuro",-1 if first else 0)}
<div><div class="t2" style="font-size:100px" data-palavras data-in="{-0.8 if first else 0}" data-ritmo="0.07">Posso. Mas pago metade do que falta.</div>
<div class="lin" data-in="{o+.1:.1f}"><div class="tr"><div><i data-growx="{o+.1:.1f}" data-dur="0.6"></i></div><div class="k"><i data-growx="{o+.7:.1f}" data-dur="0.8"></i></div></div><div class="lb"><span>Trabalhou<small>1/12 a 26/12</small></span><span class="k">Faltam 30 dias<small>até 25/01, fim do contrato</small></span></div></div>
<div class="et2"><div class="l" data-in="{o+1.5:.1f}" data-from="left"><span>Receberia até o fim</span><b>R$ 2.000</b></div><div class="l k" data-in="{o+2.2:.1f}" data-from="left"><span>Pago</span><b data-pulsa="{o+2.8:.1f}" data-som="impacto">R$ 1.000</b></div></div>
<div class="rg" style="font-size:38px" data-in="{o+3.2:.1f}" data-from="left" data-pulsa="{o+4.0:.1f}">Dispensa sem justa causa, contrato sem cláusula de saída antecipada.</div></div>
<p class="fn" style="margin:0;opacity:1;color:#A3AFB8" data-in="{-.3 if first else .4}">{F2}</p></div></section>'''
def s3(first,dur,tr):
    o=-0.5 if first else 0.3
    return f'''<section class="cena blue" data-dur="{dur}" {tr} data-camera="afasta"><div class="quad livre" data-flutua></div><div class="camera" style="justify-content:space-between">{logo("sobre-azul",-1 if first else 0)}
<div><div class="t2" style="font-size:108px" data-palavras data-in="{-0.8 if first else 0}" data-ritmo="0.07">A metade não vem sozinha.</div>
<div class="dia"><div class="b" data-in="{o+.2:.1f}" data-from="left">Multa do FGTS<b>40%</b><small>dos depósitos feitos no contrato</small></div><div class="b" data-in="{o+1.1:.1f}" data-from="right">Prazo para pagar<b data-pulsa="{o+1.8:.1f}">10 dias</b><small>a partir do fim do contrato</small></div></div>
<div class="cmp" style="margin-top:40px" data-in="{o+2.5:.1f}" data-from="left" data-pulsa="{o+3.3:.1f}" data-som="impacto">E ainda tem o acerto normal da saída.</div></div>
<p class="fn" style="margin:0;color:rgba(255,255,255,.95);opacity:1" data-in="{-.3 if first else .4}">{F3}</p></div></section>'''
passos=[("Leio a data final do contrato","Falta pouco? Comparo com esperar o fim."),("Procuro a cláusula de saída antecipada","Se ela existe, vale a regra do aviso prévio."),("Veio por agência de temporários?","A lei é outra. Falo com a agência."),("Somo tudo antes de avisar","Metade do que falta, FGTS e acerto."),("Pergunto ao contador","Inclusive se a pessoa tem estabilidade.")]
def s4(anim,dur=0,tr=''):
    it=''.join(f'<div class="it" {f"""data-in="{.6+.5*i:.2f}" data-from="left" """ if anim else ""}><span class="n">{i+1}</span><span>{a}<small>{b}</small></span></div>' for i,(a,b) in enumerate(passos))
    return f'''<section class="cena cloud" data-dur="{dur}" {tr} data-camera="desliza"><div class="camera" style="justify-content:space-between"><img class="logo" src="marca/logos/mentor-logo-claro.svg" style="align-self:flex-start"><div><div class="rot"><span class="marcador acc-bg"></span>Na prática, esta semana</div><div class="t2" style="font-size:96px;margin-top:22px" {'data-palavras data-in="0" data-ritmo="0.06"' if anim else ''}>Antes de dispensar</div><div class="ck">{it}</div></div><p class="fn" style="margin:0;color:var(--muted-light);opacity:1">Fonte: CLT, arts. 479 e 481; Decreto 99.684/1990, art. 14.</p></div></section>'''
def cta(anim,pal,txt,dur=0,tam=170):
    a=lambda s: s if anim else ''
    return f'''<section class="cena blue" data-dur="{dur}" data-trans="zoom" data-camera="aproxima"><div class="quad livre" style="top:auto;bottom:-120px" {a('data-flutua')}></div><div class="camera"><img src="marca/logos/mentor-logo-sobre-azul.svg" style="height:96px;align-self:flex-start" {a('data-in="0"')}><div class="fala" style="font-size:96px;margin-top:56px" {a('data-palavras data-in="0.05"')}>Comente</div><div class="cta" style="font-size:{tam}px" {a('data-in="0.2" data-from="zoom" data-pulsa="0.9" data-som="impacto"')}>{pal}</div><div class="fala" style="font-size:64px;margin-top:24px" {a('data-palavras data-in="0.35" data-ritmo="0.05"')}>{txt}</div></div></section>'''
T='que eu te mando a planilha da saída antecipada.'
(D/'p2/s2.html').write_text(doc(s2(True,5.5,'')));(D/'p2/s3.html').write_text(doc(s3(True,5.5,'')))
(D/'p2/s4.html').write_text(doc(s4(False)));(D/'p2/s5.html').write_text(doc(cta(False,'RESCISÃO',T,0,186)))
bar=lambda r,v,w,c,i,cor: f'''<div style="display:flex;justify-content:space-between;font-size:40px;{cor}"><span>{r}</span><b style="font-family:'Geist Mono'">{v}</b></div><div style="height:60px;border-radius:14px;position:relative;overflow:hidden;background:rgba(30,39,46,.08)"><i style="position:absolute;inset:0 auto 0 0;width:{w}%;border-radius:14px;background:{c}" data-growx="{i}" data-dur="1.0"></i></div>'''
c1=f'''<section class="cena cloud" data-dur="3.0" data-camera="aproxima"><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-claro.svg" data-in="-1"><div class="t1" style="font-size:104px;margin-top:60px" data-palavras data-in="-0.9" data-ritmo="0.08">Contratei até janeiro. Posso dispensar antes?</div><div style="margin-top:44px;display:flex;flex-direction:column;gap:18px" data-in="-0.5">
{bar("Receberia até o fim","R$ 2.000",100,"#C5CBD3",-0.3,"")}{bar("Pago se dispenso","R$ 1.000",50,"var(--blue)",0.5,"color:var(--blue);font-weight:600")}<div style="font-size:34px;color:var(--muted-light);line-height:1.3">Exemplo: faltam 30 dias.<br>Fonte: CLT, art. 479.</div></div></div></section>'''
(D/'p2/video.html').write_text(doc(c1+s2(False,5.4,'data-trans="empurra"')+s3(False,4.9,'data-trans="mascara"')+s4(True,4.5,'data-trans="sobe"')+cta(True,'RESCISÃO',T,2.6,162)))
json.dump({"fundo":"cloud","titulo":"Contratei até janeiro. Posso dispensar antes?","apoio":"Exemplo: faltam 30 dias, salário de R$ 2 mil. Fonte: CLT, art. 479.","previa":{"tipo":"barras","series":[{"rotulo":"Falta R$","valor":2},{"rotulo":"Pago R$","valor":1,"destaque":True}],"sufixo":" mil"},"chamada":"Arraste para ver a conta"},open(D/'p2/capa.json','w'),ensure_ascii=False,indent=1)
# ---------- p3 reel
rc=est('/p3/reel.html')+'''
.bal{display:flex;align-items:flex-end;gap:24px;margin-top:34px}
.bal .pes i{width:84px;height:84px;background:#A3AFB8}.bal .pes s{width:130px;height:90px;background:#A3AFB8}
.bal .f{position:relative;background:#F5F6FA;color:var(--night);border-radius:30px;padding:26px 38px;font-size:56px;font-weight:600;margin-bottom:60px}.bal .f:before{content:"";position:absolute;left:-22px;bottom:26px;border:16px solid transparent;border-right-color:#F5F6FA;border-left:0}
.etq{position:relative;height:250px;margin-top:30px;width:760px}
.etq>div{position:absolute;inset:0;border-radius:30px 125px 125px 30px;display:flex;align-items:center;padding-left:44px;font:800 170px "Saira";line-height:1;white-space:nowrap}
.etq>div:after{content:"";position:absolute;right:56px;top:101px;width:48px;height:48px;border-radius:50%;background:var(--night)}
.etq .a{background:#46535E;color:#F5F6FA}.etq .b{background:var(--cyan);color:var(--night)}
.mo{display:flex;gap:12px;margin-top:36px;align-items:center}.mo i{width:68px;height:68px;border-radius:50%;border:8px solid var(--cyan);display:flex;align-items:center;justify-content:center;font:800 34px "Saira";color:var(--cyan)}
.mo span{font-size:40px;font-weight:600;margin-left:6px;white-space:nowrap}
'''
d,v,n=187-180,10,26
assert d==7 and d*v==70 and d*v*n==1820
moe=''.join(f'<i data-in="{1.35+.13*i:.2f}" data-from="down" data-som="tick">1</i>' for i in range(d))
def b2(r,val,w,i,k=''): return f'<div class="{k}" data-in="{i}" data-from="left"><div class="h"><span>{r}</span><b>{val}</b></div><div class="t"><i style="width:{w:.2f}%" data-growx="{i+.1:.1f}" data-dur="0.8"></i></div></div>'
(D/'p3/reel.html').write_text(pg(rc,f'''
<section class="cena night" data-dur="3.5" data-camera="aproxima"><div class="quadrado livre" style="width:460px;height:460px;left:860px;top:1380px;background:rgba(0,206,201,.10)" data-flutua></div><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-escuro.svg" data-in="-1">
<div class="t1" style="font-size:112px;margin-top:80px" data-palavras data-in="-0.9" data-ritmo="0.07">Arredondei o preço. Quanto custou?</div>
<div class="bal"><div class="pes" data-in="-0.8"><i></i><s></s></div><div class="f" data-in="-0.6" data-from="left">Faz por 180?</div></div>
<div class="etq"><div class="a" data-in="-0.7">R$ 187</div><div class="b" data-in="0.65" data-from="zoom" data-pulsa="1.1" data-som="impacto">R$ 180</div></div>
<div class="mo">{moe}<span data-in="2.35">R$ 7 a menos</span></div><p class="ap" style="font-size:34px;margin-top:20px;color:#A3AFB8" data-in="-0.5">Valores de exemplo.</p></div></section>
<section class="cena blue" data-dur="3.8" data-trans="empurra" data-camera="desliza"><div class="bigm livre" style="right:-60px;top:1500px" data-in="0" data-flutua>− 7</div><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-sobre-azul.svg" data-in="0">
<div class="t2" style="font-size:104px;margin-top:80px" data-palavras data-in="0" data-ritmo="0.06">R$ 7 por venda. No mês, R$ 1.820.</div>
<div class="at" style="gap:26px">{b2("1 venda","R$ 7",700/1820,.3)}{b2("1 dia, 10 vendas","R$ 70",7000/1820,.9)}{b2("1 mês, 26 dias","R$ 1.820",100,1.5,"k")}</div>
<div class="fala" style="font-size:50px;margin-top:36px;max-width:760px;color:var(--night)" data-in="2.3" data-from="left" data-pulsa="2.9" data-som="impacto">O custo não muda. Sai do meu lucro.</div></div></section>
<section class="cena cloud" data-dur="3.1" data-trans="mascara" data-camera="afasta"><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-claro.svg" data-in="0"><div class="rot" data-in="0" style="margin-top:40px"><span class="marcador acc-bg"></span>Na prática, antes de abrir</div>
<div class="passos"><div class="p" data-in="0.1" data-from="left"><span class="n">1</span><span>Defino o desconto máximo da loja</span></div><div class="p" data-in="0.7" data-from="left"><span class="n">2</span><span>Passou disso? A equipe me chama</span></div><div class="p" data-in="1.3" data-from="left"><span class="n" data-pulsa="2.1">3</span><span>Anoto cada desconto na venda</span></div></div></div></section>
{cta(True,'DESCONTO','que eu te mando a planilha dos descontos.',2.0,152)}'''))
