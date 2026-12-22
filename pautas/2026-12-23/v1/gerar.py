import json,re
from pathlib import Path
D=Path('pautas/2026-12-23/v1'); V='pautas/2026-12-22/v1'
for s in ('p1','p2','p3'): (D/s).mkdir(parents=True,exist_ok=True)
est=lambda f: re.search(r'<style>(.*?)</style>',open(V+f).read(),re.S).group(1)
pg=lambda css,b: f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><link rel="stylesheet" href="marca/reel.css"><style>{css}</style></head><body>{b}</body></html>'
# ---------- p1 story (blue, Contratos): contratos que reajustam em janeiro
css=est('/p1/story.html')+'''
 .cx2{display:none}
 .m{grid-template-columns:1fr 220px 170px}.m span{white-space:nowrap}
 .doc{position:absolute;right:-170px;top:540px;width:380px;height:480px;border:34px solid rgba(30,39,46,.12);border-radius:30px}
 .doc:after{content:"";position:absolute;left:40px;right:90px;top:80px;height:34px;background:rgba(30,39,46,.12);box-shadow:0 90px 0 rgba(30,39,46,.12),0 180px 0 rgba(30,39,46,.12)}
'''
ctr=[('Aluguel da loja','IGP-M','janeiro'),('Sistema e internet','IPCA','janeiro'),('Limpeza','sem índice','sem data')]
assert sum(1 for *_,m in ctr if m=='janeiro')==2
li=''.join(f'<div class="m {"f" if m=="janeiro" else ""}"><span>{a}</span><span style="text-align:left;color:inherit">{i}</span><span>{m}</span></div>' for a,i,m in ctr)
P=lambda L: ''.join(f'<div class="p"><span class="n">{i}</span><span>{t}</span></div>' for i,t in enumerate(L,1))
(D/'p1/story.html').write_text(pg(css,f'''
<section class="cena blue"><div class="doc livre"></div><div class="camera">
<img class="logo" src="marca/logos/mentor-logo-sobre-azul.svg" style="height:64px;align-self:flex-start">
<div><div class="q" style="font-size:104px">Janeiro chega. Qual contrato reajusta?</div></div>
<div><div class="ex"><div class="tt"><span>Contratos que eu pago</span><small>exemplo</small></div>{li}
<div class="tt2"><span>Reajustam em janeiro</span><b>2 de 3</b></div></div>
<div class="ps" style="margin-top:24px">{P(["Separo os que fazem aniversário em janeiro","Confiro na cláusula o índice e o mês","Calculo o valor novo antes do boleto"])}</div></div>
<div class="resp"><div class="p1">Responda este story com</div><div class="k">REAJUSTE</div><div class="s">e eu te mando a planilha dos reajustes.</div><div class="c">Hoje, 12h15, no feed: fechar às 22h e abrir às 7h.</div></div>
</div></section>'''))
# ---------- p2 carrossel (cloud, Pessoas): 11 horas entre jornadas
base=est('/p2/s2.html')
doc=lambda b: pg(base,b)
def logo(v,i): return f'<img class="logo" src="marca/logos/mentor-logo-{v}.svg" data-in="{i}" style="align-self:flex-start">'
sai,volta,minimo=22,7,11
desc=(24-sai)+volta
assert desc==9 and (sai+minimo)%24==9
F2='Exemplo: saída às 22h do dia 23. Fonte: CLT, art. 66.'
F3='Fonte: CLT, art. 59, caput e § 1º.'
def s2(first,dur,tr):
    o=-0.6 if first else 0.2
    rows=[("Tenho",desc/minimo*100,"9 h",False),("Mínimo",100,"11 h",True)]
    li=''.join(f'<div class="l" data-in="{o+.1+.4*i:.2f}" data-from="left"><span>{r}</span><div class="tr">'+(f'<u style="width:{w:.2f}%" data-growx="{o+.3+.4*i:.2f}" data-dur="0.7"></u>' if k else f'<i style="width:{w:.2f}%" data-growx="{o+.3+.4*i:.2f}" data-dur="0.7"></i>')+f'</div><b>{v}</b></div>' for i,(r,w,v,k) in enumerate(rows))
    return f'''<section class="cena night" data-dur="{dur}" {tr} data-camera="desliza"><div class="big livre" style="right:-80px;top:1010px;font-size:420px" data-flutua>11</div><div class="camera" style="justify-content:space-between">{logo("escuro",-1 if first else 0)}
<div><div class="t2" style="font-size:100px" data-palavras data-in="{-0.8 if first else 0}" data-ritmo="0.07">Não. Entre jornadas, 11 horas de descanso.</div>
<div class="pc">{li}</div>
<div class="et2"><div class="l" data-in="{o+1.3:.1f}" data-from="left"><span>Saiu às 22h</span><b>volta às 7h</b></div><div class="l k" data-in="{o+1.9:.1f}" data-from="left"><span>Com 11 horas</span><b data-pulsa="{o+2.5:.1f}" data-som="impacto">9h</b></div></div>
<div class="rg" style="font-size:38px" data-in="{o+2.9:.1f}" data-from="left" data-pulsa="{o+3.7:.1f}">Quem fecha a loja não abre no dia seguinte.</div></div>
<p class="fn" style="margin:0;opacity:1;color:#A3AFB8" data-in="{-.3 if first else .4}">{F2}</p></div></section>'''
def s3(first,dur,tr):
    o=-0.5 if first else 0.3
    return f'''<section class="cena blue" data-dur="{dur}" {tr} data-camera="afasta"><div class="quad livre" data-flutua></div><div class="camera" style="justify-content:space-between">{logo("sobre-azul",-1 if first else 0)}
<div><div class="t2" style="font-size:108px" data-palavras data-in="{-0.8 if first else 0}" data-ritmo="0.07">E se o dia 24 for mais longo?</div>
<div class="dia"><div class="b" data-in="{o+.2:.1f}" data-from="left">Hora extra por dia<b>até 2</b><small>por acordo ou convenção</small></div><div class="b" data-in="{o+1.1:.1f}" data-from="right">Cada hora extra<b data-pulsa="{o+1.8:.1f}">+50%</b><small>no mínimo, sobre a hora normal</small></div></div>
<div class="cmp" style="margin-top:40px" data-in="{o+2.5:.1f}" data-from="left" data-pulsa="{o+3.3:.1f}" data-som="impacto">Monto a escala antes, não no dia.</div></div>
<p class="fn" style="margin:0;color:rgba(255,255,255,.95);opacity:1" data-in="{-.3 if first else .4}">{F3}</p></div></section>'''
passos=[("Anoto a hora que cada um sai no dia 23","Inclusive quem fecha o caixa."),("Somo 11 horas","É a hora mínima de volta."),("Quem fecha não abre","Divido a equipe em dois turnos."),("Hora extra só até 2 por dia","E pago 50% a mais, no mínimo."),("Confirmo a escala com o contador","A convenção pode ter regra própria.")]
def s4(anim,dur=0,tr=''):
    it=''.join(f'<div class="it" {f"""data-in="{.6+.5*i:.2f}" data-from="left" """ if anim else ""}><span class="n">{i+1}</span><span>{a}<small>{b}</small></span></div>' for i,(a,b) in enumerate(passos))
    return f'''<section class="cena cloud" data-dur="{dur}" {tr} data-camera="desliza"><div class="camera" style="justify-content:space-between"><img class="logo" src="marca/logos/mentor-logo-claro.svg" style="align-self:flex-start"><div><div class="rot"><span class="marcador acc-bg"></span>Na prática, esta semana</div><div class="t2" style="font-size:96px;margin-top:22px" {'data-palavras data-in="0" data-ritmo="0.06"' if anim else ''}>Escala do dia 24 e do dia 31</div><div class="ck">{it}</div></div><p class="fn" style="margin:0;color:var(--muted-light);opacity:1">Fonte: CLT, arts. 59 e 66.</p></div></section>'''
def cta(anim,pal,txt,dur=0,tam=170):
    a=lambda s: s if anim else ''
    return f'''<section class="cena blue" data-dur="{dur}" data-trans="zoom" data-camera="aproxima"><div class="quad livre" style="top:auto;bottom:-120px" {a('data-flutua')}></div><div class="camera"><img src="marca/logos/mentor-logo-sobre-azul.svg" style="height:96px;align-self:flex-start" {a('data-in="0"')}><div class="fala" style="font-size:96px;margin-top:56px" {a('data-palavras data-in="0.05"')}>Comente</div><div class="cta" style="font-size:{tam}px" {a('data-in="0.2" data-from="zoom" data-pulsa="0.9" data-som="impacto"')}>{pal}</div><div class="fala" style="font-size:64px;margin-top:24px" {a('data-palavras data-in="0.35" data-ritmo="0.05"')}>{txt}</div></div></section>'''
T='que eu te mando a planilha das 11 horas.'
(D/'p2/s2.html').write_text(doc(s2(True,5.5,'')));(D/'p2/s3.html').write_text(doc(s3(True,5.5,'')))
(D/'p2/s4.html').write_text(doc(s4(False)));(D/'p2/s5.html').write_text(doc(cta(False,'DESCANSO',T,0,180)))
bar=lambda r,v,w,c,i,cor: f'''<div style="display:flex;justify-content:space-between;font-size:40px;{cor}"><span>{r}</span><b style="font-family:'Geist Mono'">{v}</b></div><div style="height:60px;border-radius:14px;position:relative;overflow:hidden;background:rgba(30,39,46,.08)"><i style="position:absolute;inset:0 auto 0 0;width:{w}%;border-radius:14px;background:{c}" data-growx="{i}" data-dur="1.0"></i></div>'''
c1=f'''<section class="cena cloud" data-dur="3.0" data-camera="aproxima"><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-claro.svg" data-in="-1"><div class="t1" style="font-size:100px;margin-top:60px" data-palavras data-in="-0.9" data-ritmo="0.08">Fechei às 22h. Abro às 7h com a mesma equipe?</div><div style="margin-top:44px;display:flex;flex-direction:column;gap:18px" data-in="-0.5">
{bar("Descanso de 22h às 7h","9 h",round(desc/minimo*100,2),"#C5CBD3",-0.3,"")}{bar("Mínimo entre jornadas","11 h",100,"var(--blue)",0.5,"color:var(--blue);font-weight:600")}<div style="font-size:34px;color:var(--muted-light);line-height:1.3">Exemplo: saída às 22h do dia 23.<br>Fonte: CLT, art. 66.</div></div></div></section>'''
(D/'p2/video.html').write_text(doc(c1+s2(False,5.4,'data-trans="empurra"')+s3(False,4.9,'data-trans="mascara"')+s4(True,4.5,'data-trans="sobe"')+cta(True,'DESCANSO',T,2.6,150)))
json.dump({"fundo":"cloud","titulo":"Fechei às 22h. Abro às 7h com a mesma equipe?","apoio":"Exemplo: saída às 22h do dia 23. Fonte: CLT, art. 66.","previa":{"tipo":"barras","series":[{"rotulo":"Descanso","valor":9},{"rotulo":"Mínimo","valor":11,"destaque":True}],"sufixo":" h"},"chamada":"Arraste para ver a conta"},open(D/'p2/capa.json','w'),ensure_ascii=False,indent=1)
# ---------- p3 reel (night, Financeiro, teste 3/5 abertura ilustrada): caixa cheio no Natal
rc=est('/p3/reel.html')+'''
.gav{margin-top:60px;position:relative;width:800px;height:300px}
.gav .cx{position:absolute;inset:0;border-radius:30px;background:#46535E;box-shadow:inset 0 -26px 0 #3A454F}
.gav .div{position:absolute;top:34px;bottom:60px;display:flex;gap:22px;left:40px;right:40px}
.gav .div>span{flex:1;border-radius:16px;background:#2C363E;position:relative;overflow:hidden}
.gav .div>span i{position:absolute;left:12px;right:12px;bottom:12px;border-radius:10px;background:var(--cyan)}
.gav .pux{position:absolute;left:320px;bottom:16px;width:160px;height:22px;border-radius:11px;background:#A3AFB8}
.gav .tg{position:absolute;left:auto;right:20px;top:-110px;background:#F5F6FA;color:var(--night);border-radius:20px 70px 70px 20px;padding:16px 70px 16px 30px;font:800 70px "Saira";line-height:1;white-space:nowrap}
.gav .tg small{display:block;font:600 28px "Geist";color:#5B6670}
'''
venda,merc,imp,taxa=10000,6000,600,300
sobra=venda-merc-imp-taxa
assert sobra==3100 and imp==venda*0.06 and taxa==venda*0.03
alt=[78,92,64,85]
gv=''.join(f'<span><i style="height:{h}%" data-in="{-0.8+.12*k:.2f}" data-from="down" data-som="pop"></i></span>' for k,h in enumerate(alt))
def b2(r,val,w,i,k=''): return f'<div class="{k}" data-in="{i}" data-from="left"><div class="h"><span>{r}</span><b>{val}</b></div><div class="t"><i style="width:{w:.2f}%" data-growx="{i+.1:.1f}" data-dur="0.8"></i></div></div>'
(D/'p3/reel.html').write_text(pg(rc,f'''
<section class="cena night" data-dur="3.5" data-camera="aproxima"><div class="quadrado livre" style="width:460px;height:460px;left:860px;top:1380px;background:rgba(0,206,201,.10)" data-flutua></div><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-escuro.svg" data-in="-1">
<div class="t1" style="font-size:112px;margin-top:80px" data-palavras data-in="-0.9" data-ritmo="0.07">Caixa cheio no Natal. Quanto é meu?</div>
<div class="gav" style="margin-top:200px"><div class="cx" data-in="-0.9"></div><div class="div">{gv}</div><div class="pux"></div><div class="tg" data-in="-0.6" data-from="down">R$ 10.000<small>vendidos no dia</small></div></div>
<div class="sm" data-in="1.4" data-from="left" data-pulsa="2.0" data-som="impacto">Entrou tudo. <b>Nem tudo é meu.</b></div><p class="ap" style="font-size:34px;margin-top:20px;color:#A3AFB8" data-in="-0.5">Valores de exemplo.</p></div></section>
<section class="cena blue" data-dur="4.0" data-trans="empurra" data-camera="desliza"><div class="bigm livre" style="right:-60px;top:1500px" data-in="0" data-flutua>− 6.900</div><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-sobre-azul.svg" data-in="0">
<div class="t2" style="font-size:92px;margin-top:50px" data-palavras data-in="0" data-ritmo="0.06">Tiro mercadoria, imposto e taxa.</div>
<div class="at" style="gap:12px;margin-top:30px">{b2("Entrou no caixa","R$ 10.000",100,.3)}{b2("Mercadoria para repor","R$ 6.000",60,.8)}{b2("Imposto e taxa do cartão","R$ 900",9,1.3)}{b2("Sobra antes das contas","R$ 3.100",31,1.8,"k")}</div>
<div class="fala" style="font-size:50px;margin-top:22px;max-width:760px;color:var(--night)" data-in="2.6" data-from="left" data-pulsa="3.2" data-som="impacto">O resto já tinha dono.</div></div></section>
<section class="cena cloud" data-dur="3.1" data-trans="mascara" data-camera="afasta"><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-claro.svg" data-in="0"><div class="rot" data-in="0" style="margin-top:40px"><span class="marcador acc-bg"></span>Na prática, no fim de cada dia</div>
<div class="passos"><div class="p" data-in="0.1" data-from="left"><span class="n">1</span><span>Separo o imposto e a reposição</span></div><div class="p" data-in="0.7" data-from="left"><span class="n">2</span><span>Guardo numa conta só para isso</span></div><div class="p" data-in="1.3" data-from="left"><span class="n" data-pulsa="2.1">3</span><span>Retiro só o que sobrou</span></div></div></div></section>
{cta(True,'SOBRA','que eu te mando a planilha do caixa do Natal.',2.0,190)}'''))
