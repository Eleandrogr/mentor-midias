import json,re
from pathlib import Path
D=Path('pautas/2026-12-31/v1'); V='pautas/2026-12-30/v1'
for s in ('p1','p2','p3'): (D/s).mkdir(parents=True,exist_ok=True)
est=lambda f: re.search(r'<style>(.*?)</style>',open(V+f).read(),re.S).group(1)
pg=lambda css,b: f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><link rel="stylesheet" href="marca/reel.css"><style>{css}</style></head><body>{b}</body></html>'
br=lambda v: 'R$ '+f'{v:,.0f}'.replace(',','.')
# ---------- p1 story (blue, Vendas): o obrigado de 31/12 para quem comprou no ano
css=est('/p1/story.html')+'''
 .cal{display:none}
 .bal{position:absolute;right:-170px;top:620px;width:430px;height:330px;border:30px solid rgba(30,39,46,.12);border-radius:60px 60px 60px 0}
 .msg{font-size:40px;line-height:1.3;margin-top:14px;padding:18px 24px;border-left:8px solid var(--blue);background:#fff;border-radius:12px}
 .msg i{font-style:normal;color:var(--blue);font-weight:600}
'''
P=lambda L: ''.join(f'<div class="p"><span class="n">{i}</span><span>{t}</span></div>' for i,t in enumerate(L,1))
(D/'p1/story.html').write_text(pg(css,f'''
<section class="cena blue"><div class="bal livre"></div><div class="camera">
<img class="logo" src="marca/logos/mentor-logo-sobre-azul.svg" style="height:64px;align-self:flex-start">
<div><div class="q" style="font-size:96px">Último dia do ano. Já agradeci quem comprou?</div></div>
<div><div class="ex"><div class="tt"><span>Minha mensagem de hoje</span><small>modelo</small></div>
<div class="msg">Oi, <i>[nome]</i>. Obrigado por comprar com a gente em 2026. Feliz Ano Novo. Em janeiro, abrimos dia <i>[dia]</i>.</div></div>
<div class="ps" style="margin-top:22px">{P(["Pego os 20 clientes que mais compraram","Mando pelo canal onde compraram","Sem oferta: hoje é só obrigado"])}</div></div>
<div class="resp"><div class="p1">Responda este story com</div><div class="k">ANO</div><div class="s">e eu te mando 3 mensagens prontas de Ano Novo.</div><div class="c">Hoje, 12h15, no feed: o dinheiro parado na conta.</div></div>
</div></section>'''))
# ---------- p2 carrossel (cloud, Financeiro): dinheiro parado na conta corrente × rendendo perto da Selic
SEL=13.75; SALDO=20000; AM=(1+SEL/100)**(1/12)-1
M1=round(SALDO*AM); A12=round(SALDO*SEL/100); assert (M1,A12)==(216,2750)
FONTE='Fonte: Banco Central, ata da 283ª reunião do Copom (9/12/2026): Selic em 13,75% ao ano.'
base=est('/p2/s2.html')+'''
.iv .l b{font-size:80px}
.iv .bx small{display:block;font:600 26px "Geist Mono";color:#A3AFB8;text-transform:uppercase;margin-top:4px}
.ct .f{font-size:50px}
'''
doc=lambda b: pg(base,b)
def logo(v,i): return f'<img class="logo" src="marca/logos/mentor-logo-{v}.svg" data-in="{i}" style="align-self:flex-start">'
def s2(first,dur,tr):
    o=-0.6 if first else 0.2
    return f'''<section class="cena night" data-dur="{dur}" {tr} data-camera="desliza"><div class="big livre" style="right:-60px;top:1010px;font-size:400px" data-flutua>R$ 0</div><div class="camera" style="justify-content:space-between">{logo("escuro",-1 if first else 0)}
<div><div class="t2" style="font-size:92px" data-palavras data-in="{-0.8 if first else 0}" data-ritmo="0.07">Parado na conta, rende zero.</div>
<div class="iv"><div class="bx" data-in="{o+.2:.1f}" data-from="left" data-pulsa="{o+3.3:.1f}"><div class="l"><span>No caixa da empresa<small>valor de exemplo</small></span><b>{br(SALDO)}</b></div></div>
<div class="bx" data-in="{o+.8:.1f}" data-from="left"><div class="l"><span>Parado 12 meses<small>conta corrente</small></span><b>R$ 0</b></div><div class="tr"><i style="width:2%;background:#5D6A75" data-growx="{o+.9:.1f}" data-dur="0.9"></i></div></div>
<div class="bx d" data-in="{o+1.5:.1f}" data-from="left" data-pulsa="{o+2.3:.1f}" data-som="impacto"><div class="l"><span>Rendendo a Selic<small>13,75% ao ano, antes do IR</small></span><b>{br(A12)}</b></div><div class="tr"><i style="width:100%;background:var(--cyan)" data-growx="{o+1.6:.1f}" data-dur="0.9"></i></div></div></div></div>
<p class="fn" style="margin:0;opacity:1;color:#A3AFB8" data-in="{-.3 if first else .4}">Exemplo. Fonte: Banco Central, Copom (9/12/2026).</p></div></section>'''
def s3(first,dur,tr):
    o=-0.5 if first else 0.3
    return f'''<section class="cena blue" data-dur="{dur}" {tr} data-camera="afasta"><div class="quad livre" data-flutua></div><div class="camera" style="justify-content:space-between">{logo("sobre-azul",-1 if first else 0)}
<div><div class="t2" style="font-size:100px" data-palavras data-in="{-0.8 if first else 0}" data-ritmo="0.07">Quanto eu deixo na conta?</div>
<div class="ct"><div class="f" data-in="{o+.2:.1f}" data-from="left">Fica: o que pago em 30 dias<small>boletos, salários, impostos</small></div>
<div class="f r" data-in="{o+1.0:.1f}" data-from="left">Rende: o que sobra<small>aplicação com resgate no mesmo dia</small></div></div>
<div class="res2" data-in="{o+1.8:.1f}" data-from="zoom" data-pulsa="{o+2.5:.1f}" data-som="impacto"><b style="font-size:150px">+{M1}</b><span>reais por mês<br>no exemplo</span></div>
<div class="cmp" style="margin-top:30px" data-in="{o+2.6:.1f}" data-from="left">A aplicação do meu banco pode render menos.</div></div>
<p class="fn" style="margin:0;color:rgba(255,255,255,.95);opacity:1" data-in="{-.3 if first else .4}">Exemplo: R$ 20 mil, antes do IR. {FONTE}</p></div></section>'''
passos=[("Somo o que pago em 30 dias","Boletos, salários, impostos."),("Deixo esse valor na conta","É o caixa de janeiro."),("O resto vai para aplicação","Com resgate no mesmo dia."),("Comparo a taxa com a Selic","Quanto rende de verdade?"),("Confiro IR e tarifa","Com o gerente e o contador.")]
def s4(anim,dur=0,tr=''):
    it=''.join(f'<div class="it" {f"""data-in="{.6+.5*i:.2f}" data-from="left" """ if anim else ""}><span class="n">{i+1}</span><span>{a}<small>{b}</small></span></div>' for i,(a,b) in enumerate(passos))
    return f'''<section class="cena cloud" data-dur="{dur}" {tr} data-camera="desliza"><div class="camera" style="justify-content:space-between"><img class="logo" src="marca/logos/mentor-logo-claro.svg" style="align-self:flex-start"><div><div class="rot"><span class="marcador acc-bg"></span>Na prática, esta semana</div><div class="t2" style="font-size:96px;margin-top:22px" {'data-palavras data-in="0" data-ritmo="0.06"' if anim else ''}>Meu caixa está parado?</div><div class="ck">{it}</div></div><p class="fn" style="margin:0;color:var(--muted-light);opacity:1">Não é recomendação de investimento. {FONTE}</p></div></section>'''
def cta(anim,pal,txt,dur=0,tam=170):
    a=lambda s: s if anim else ''
    return f'''<section class="cena blue" data-dur="{dur}" data-trans="zoom" data-camera="aproxima"><div class="quad livre" style="top:auto;bottom:-120px" {a('data-flutua')}></div><div class="camera"><img src="marca/logos/mentor-logo-sobre-azul.svg" style="height:96px;align-self:flex-start" {a('data-in="0"')}><div class="fala" style="font-size:96px;margin-top:56px" {a('data-palavras data-in="0.05"')}>Comente</div><div class="cta" style="font-size:{tam}px" {a('data-in="0.2" data-from="zoom" data-pulsa="0.9" data-som="impacto"')}>{pal}</div><div class="fala" style="font-size:64px;margin-top:24px" {a('data-palavras data-in="0.35" data-ritmo="0.05"')}>{txt}</div></div></section>'''
T='que eu te mando a planilha do caixa parado.'
(D/'p2/s2.html').write_text(doc(s2(True,5.6,'')));(D/'p2/s3.html').write_text(doc(s3(True,5.2,'')))
(D/'p2/s4.html').write_text(doc(s4(False)));(D/'p2/s5.html').write_text(doc(cta(False,'RENDE',T,0,220)))
bar=lambda r,v,w,c,i,cor: f'''<div style="display:flex;justify-content:space-between;font-size:46px;{cor}"><span>{r}</span><b style="font-family:'Geist Mono'">{v}</b></div><div style="height:96px;border-radius:16px;position:relative;overflow:hidden;background:rgba(30,39,46,.08)"><i style="position:absolute;inset:0 auto 0 0;width:{w}%;border-radius:14px;background:{c}" data-growx="{i}" data-dur="1.0"></i></div>'''
c1=f'''<section class="cena cloud" data-dur="3.0" data-camera="aproxima"><div class="camera" style="justify-content:space-between"><div><img class="logo topo" src="marca/logos/mentor-logo-claro.svg" data-in="-1"><div class="t1" style="font-size:96px;margin-top:60px" data-palavras data-in="-0.9" data-ritmo="0.08">Deixo o dinheiro do caixa parado na conta?</div></div><div style="margin-top:60px;display:flex;flex-direction:column;gap:24px" data-in="-0.5">
{bar("1 mês rendendo a Selic",br(M1),round(M1/A12*100,1),"#C5CBD3",-0.3,"")}{bar("12 meses rendendo a Selic",br(A12),100,"var(--blue)",0.5,"color:var(--blue);font-weight:600")}<div style="font-size:46px;line-height:1.3;margin-top:20px;font-weight:600">R$ 20 mil de exemplo. Parado, rende zero.</div></div><p class="fn" style="margin:0;opacity:1;color:var(--muted-light)" data-in="-0.3">Antes do IR. {FONTE}</p></div></section>'''
(D/'p2/video.html').write_text(doc(c1+s2(False,5.6,'data-trans="empurra"')+s3(False,5.0,'data-trans="mascara"')+s4(True,4.5,'data-trans="sobe"')+cta(True,'RENDE',T,2.6,200)))
json.dump({"fundo":"cloud","titulo":"Deixo o dinheiro do caixa parado na conta?","apoio":"R$ 20 mil de exemplo rendendo a Selic, antes do IR. Fonte: Banco Central, Copom (9/12/2026).","previa":{"tipo":"barras","series":[{"rotulo":"1 mês","valor":M1},{"rotulo":"12 meses","valor":A12,"destaque":True}]},"chamada":"Arraste para separar o caixa"},open(D/'p2/capa.json','w'),ensure_ascii=False,indent=1)
# ---------- p3 reel (night, Contratos): subi o preço no caixa e a etiqueta ficou — TESTE 2/5: CTA visível no quadro 0
ET,SI,QT=49.90,54.90,30; DIF=round(SI-ET,2); PERDA=round(DIF*QT,2); assert (DIF,PERDA)==(5.0,150.0)
rc=est('/p3/reel.html')+'''
.chip{display:block;z-index:5;position:absolute;right:150px;top:250px;background:var(--cyan);color:var(--night);border-radius:40px;padding:8px 26px;font:800 34px "Saira";line-height:1;white-space:nowrap}
.chip.az{background:var(--night);color:#F5F6FA}.chip.cl{background:var(--blue);color:#fff}
'''
chip=lambda c='',i='-1': f'<div class="chip {c}" data-in="{i}">Comente ETIQUETA</div>'
cad=lambda n,c,v,i,k='',fr='left': f'<div class="cad {k}" data-in="{i}" data-from="{fr}"><span>{n}<small>{c}</small></span><b>{v}</b></div>'
(D/'p3/reel.html').write_text(pg(rc,f'''
<section class="cena night" data-dur="3.0" data-camera="aproxima"><div class="quadrado livre" style="width:460px;height:460px;left:860px;top:1380px;background:rgba(0,206,201,.10)" data-flutua></div>{chip()}<div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-escuro.svg" data-in="-1">
<div class="t1" style="font-size:90px;margin-top:66px" data-palavras data-in="-0.9" data-ritmo="0.06">Subi o preço no caixa. A etiqueta ficou.</div>
{cad("Etiqueta na prateleira","preço de dezembro","49,90","-0.7")}
{cad("Preço no caixa","reajuste de janeiro","54,90","0.4","k")}
<div class="fala" style="font-size:60px;margin-top:56px;width:fit-content;transform-origin:left center" data-in="1.4" data-from="left" data-pulsa="2.2" data-som="impacto">Qual o cliente paga?</div>
<div class="tag" data-in="-0.9">exemplo</div></div></section>
<section class="cena blue" data-dur="3.8" data-trans="empurra" data-camera="desliza"><div class="bigm livre" style="right:-40px;top:1440px" data-in="0" data-flutua>menor</div>{chip('az','0')}<div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-sobre-azul.svg" data-in="0">
<div class="t2" style="font-size:92px;margin-top:50px" data-palavras data-in="0" data-ritmo="0.06">Preço diferente? O cliente paga o menor.</div>
{cad("Vendi 30 pela etiqueta","R$ 5 a menos cada","−150","0.6")}
<div class="fala" style="font-size:50px;margin-top:40px;color:var(--night);transform-origin:left center" data-in="1.5" data-from="left" data-pulsa="2.1" data-som="impacto">O reajuste que não entrou no caixa.</div>
<p class="ap" style="font-size:30px;margin-top:14px;color:rgba(255,255,255,.95)" data-in="0.2">Exemplo. Fonte: Lei 10.962/2004, art. 5º.</p></div></section>
<section class="cena cloud" data-dur="3.4" data-trans="mascara" data-camera="afasta">{chip('cl','0')}<div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-claro.svg" data-in="0"><div class="rot" data-in="0" style="margin-top:40px"><span class="marcador acc-bg"></span>Na prática, esta semana</div>
<div class="passos"><div class="p" data-in="0.1" data-from="left"><span class="n">1</span><span>Troco preço e etiqueta no mesmo dia</span></div><div class="p" data-in="0.7" data-from="left"><span class="n">2</span><span>Confiro 10 itens: etiqueta × caixa</span></div><div class="p" data-in="1.3" data-from="left"><span class="n" data-pulsa="2.0">3</span><span>Site e vitrine com o mesmo preço</span></div></div></div></section>
{cta(True,'ETIQUETA','que eu te mando o checklist da troca de preço.',2.4,160)}'''))
print('ok')
