import json,re
from pathlib import Path
D=Path('pautas/2026-12-30/v1'); V='pautas/2026-12-29/v1'
for s in ('p1','p2','p3'): (D/s).mkdir(parents=True,exist_ok=True)
est=lambda f: re.search(r'<style>(.*?)</style>',open(V+f).read(),re.S).group(1)
pg=lambda css,b: f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><link rel="stylesheet" href="marca/reel.css"><style>{css}</style></head><body>{b}</body></html>'
br=lambda v: 'R$ '+f'{v:,.0f}'.replace(',','.')
b2=lambda v: 'R$ '+f'{v:,.2f}'.replace(',','X').replace('.',',').replace('X','.')
nf=lambda v: f'{v:,.0f}'.replace(',','.')
# ---------- p1 story (blue, Financeiro): o saldo da empresa em 31/12
BAN,CX,REC,PAG=8400,600,5200,9800; POS=BAN+CX+REC-PAG; assert POS==4400
css=est('/p1/story.html')+'''
 .cx3{display:none}
 .cal{position:absolute;right:-160px;top:640px;width:420px;height:440px;border:30px solid rgba(30,39,46,.12);border-radius:30px}
 .cal:after{content:"";position:absolute;left:-30px;right:-30px;top:90px;border-top:26px solid rgba(30,39,46,.12)}
 .rr{margin-top:12px}
 .rr.k{border-top:2px dashed #C5CBD3;padding-top:14px;margin-top:16px}
'''
P=lambda L: ''.join(f'<div class="p"><span class="n">{i}</span><span>{t}</span></div>' for i,t in enumerate(L,1))
(D/'p1/story.html').write_text(pg(css,f'''
<section class="cena blue"><div class="cal livre"></div><div class="camera">
<img class="logo" src="marca/logos/mentor-logo-sobre-azul.svg" style="height:64px;align-self:flex-start">
<div><div class="q" style="font-size:96px">Quanto tenho no dia 31?</div></div>
<div><div class="ex"><div class="tt"><span>Minha foto de 31/12</span><small>exemplo</small></div>
<div class="rr"><span>Saldo nos bancos</span><b>{br(BAN)}</b></div>
<div class="rr"><span>Dinheiro no caixa</span><b>{br(CX)}</b></div>
<div class="rr"><span>A receber</span><b>+ {br(REC)}</b></div>
<div class="rr"><span>A pagar</span><b>− {br(PAG)}</b></div>
<div class="rr k"><span>Posição em 31/12</span><b>{br(POS)}</b><small>Valores de exemplo. Anote os seus.</small></div></div>
<div class="ps" style="margin-top:22px">{P(["Anoto o saldo de cada banco e do caixa","Somo o que recebo e o que pago","Guardo: é o ponto de partida de 2027"])}</div></div>
<div class="resp"><div class="p1">Responda este story com</div><div class="k">SALDO</div><div class="s">e eu te mando a planilha da foto de 31/12.</div><div class="c">Hoje, 12h15, no feed: o vale-transporte em 2027.</div></div>
</div></section>'''))
# ---------- p2 carrossel (cloud, Pessoas): desconto do vale-transporte com o salário de 2027
S26,S27=1621,1743; PASS,VIAG,DIAS=5,2,22; VT=PASS*VIAG*DIAS
D26=round(S26*0.06,2); D27=round(S27*0.06,2); EMP=round(VT-D27,2); DIF=round(D27-D26,2)
assert VT==220 and D26==97.26 and D27==104.58 and EMP==115.42 and DIF==7.32
FONTE='Fonte: Lei 7.418/1985 (art. 4º), Decreto 10.854/2021 (arts. 114 a 116) e Decreto 13.219/2026.'
base=est('/p2/s2.html')+'''
.iv .l b{font-size:80px}
.iv .bx small{display:block;font:600 26px "Geist Mono";color:#A3AFB8;text-transform:uppercase;margin-top:4px}
.ct .f{font-size:50px}
'''
doc=lambda b: pg(base,b)
def logo(v,i): return f'<img class="logo" src="marca/logos/mentor-logo-{v}.svg" data-in="{i}" style="align-self:flex-start">'
def s2(first,dur,tr):
    o=-0.6 if first else 0.2
    return f'''<section class="cena night" data-dur="{dur}" {tr} data-camera="desliza"><div class="big livre" style="right:-60px;top:1010px;font-size:420px" data-flutua>6%</div><div class="camera" style="justify-content:space-between">{logo("escuro",-1 if first else 0)}
<div><div class="t2" style="font-size:92px" data-palavras data-in="{-0.8 if first else 0}" data-ritmo="0.07">O funcionário paga até 6%.</div>
<div class="iv"><div class="bx" data-in="{o+.2:.1f}" data-from="left"><div class="l"><span>Vale do mês<small>2 passagens × 22 dias (exemplo)</small></span><b>{br(VT)}</b></div><div class="tr"><i style="width:100%;background:#5D6A75" data-growx="{o+.3:.1f}" data-dur="0.9"></i></div></div>
<div class="bx" data-in="{o+.8:.1f}" data-from="left"><div class="l"><span>Desconto: 6%<small>de {br(S27)}, o mínimo de 2027</small></span><b>{b2(D27)}</b></div><div class="tr"><i style="width:{D27/VT*100:.1f}%;background:#5D6A75" data-growx="{o+.9:.1f}" data-dur="0.9"></i></div></div>
<div class="bx d" data-in="{o+1.5:.1f}" data-from="left" data-pulsa="{o+2.3:.1f}" data-som="impacto"><div class="l"><span>A empresa paga<small>o que passa dos 6%</small></span><b>{b2(EMP)}</b></div><div class="tr"><i style="width:{EMP/VT*100:.1f}%;background:var(--cyan)" data-growx="{o+1.6:.1f}" data-dur="0.9"></i></div></div></div></div>
<p class="fn" style="margin:0;opacity:1;color:#A3AFB8" data-in="{-.3 if first else .4}">Exemplo. Fonte: Lei 7.418/1985 (art. 4º) e Decreto 13.219/2026.</p></div></section>'''
def s3(first,dur,tr):
    o=-0.5 if first else 0.3
    return f'''<section class="cena blue" data-dur="{dur}" {tr} data-camera="afasta"><div class="quad livre" data-flutua></div><div class="camera" style="justify-content:space-between">{logo("sobre-azul",-1 if first else 0)}
<div><div class="t2" style="font-size:100px" data-palavras data-in="{-0.8 if first else 0}" data-ritmo="0.07">Em janeiro, a conta muda</div>
<div class="ct"><div class="f" data-in="{o+.2:.1f}" data-from="left">2026: {b2(D26)}<small>6% de {br(S26)}, o mínimo de 2026</small></div>
<div class="f r" data-in="{o+1.0:.1f}" data-from="left">2027: {b2(D27)}<small>6% de {br(S27)}, o mínimo de 2027</small></div></div>
<div class="res2" data-in="{o+1.8:.1f}" data-from="zoom" data-pulsa="{o+2.5:.1f}" data-som="impacto"><b style="font-size:150px">+{f"{DIF:.2f}".replace(".",",")}</b><span>reais por mês<br>no desconto</span></div>
<div class="cmp" style="margin-top:30px" data-in="{o+2.6:.1f}" data-from="left">Vale custou menos? Desconto só o valor dele.</div></div>
<p class="fn" style="margin:0;color:rgba(255,255,255,.95);opacity:1" data-in="{-.3 if first else .4}">Salário mínimo como exemplo. {FONTE}</p></div></section>'''
passos=[("Atualizo o salário básico","Sem horas extras nem adicionais."),("Calculo 6% de cada um","R$ 104,58 no mínimo de 2027."),("Conto os dias de trabalho","Vale só para os dias de ida."),("Vale custou menos que 6%?","Desconto só o valor do vale."),("Confiro com o contador","A convenção pode mudar a regra.")]
def s4(anim,dur=0,tr=''):
    it=''.join(f'<div class="it" {f"""data-in="{.6+.5*i:.2f}" data-from="left" """ if anim else ""}><span class="n">{i+1}</span><span>{a}<small>{b}</small></span></div>' for i,(a,b) in enumerate(passos))
    return f'''<section class="cena cloud" data-dur="{dur}" {tr} data-camera="desliza"><div class="camera" style="justify-content:space-between"><img class="logo" src="marca/logos/mentor-logo-claro.svg" style="align-self:flex-start"><div><div class="rot"><span class="marcador acc-bg"></span>Na prática, esta semana</div><div class="t2" style="font-size:96px;margin-top:22px" {'data-palavras data-in="0" data-ritmo="0.06"' if anim else ''}>Refiz o vale de janeiro?</div><div class="ck">{it}</div></div><p class="fn" style="margin:0;color:var(--muted-light);opacity:1">{FONTE}</p></div></section>'''
def cta(anim,pal,txt,dur=0,tam=170):
    a=lambda s: s if anim else ''
    return f'''<section class="cena blue" data-dur="{dur}" data-trans="zoom" data-camera="aproxima"><div class="quad livre" style="top:auto;bottom:-120px" {a('data-flutua')}></div><div class="camera"><img src="marca/logos/mentor-logo-sobre-azul.svg" style="height:96px;align-self:flex-start" {a('data-in="0"')}><div class="fala" style="font-size:96px;margin-top:56px" {a('data-palavras data-in="0.05"')}>Comente</div><div class="cta" style="font-size:{tam}px" {a('data-in="0.2" data-from="zoom" data-pulsa="0.9" data-som="impacto"')}>{pal}</div><div class="fala" style="font-size:64px;margin-top:24px" {a('data-palavras data-in="0.35" data-ritmo="0.05"')}>{txt}</div></div></section>'''
T='que eu te mando a planilha do desconto do vale-transporte.'
(D/'p2/s2.html').write_text(doc(s2(True,5.6,'')));(D/'p2/s3.html').write_text(doc(s3(True,5.2,'')))
(D/'p2/s4.html').write_text(doc(s4(False)));(D/'p2/s5.html').write_text(doc(cta(False,'VALE',T,0,220)))
bar=lambda r,v,w,c,i,cor: f'''<div style="display:flex;justify-content:space-between;font-size:46px;{cor}"><span>{r}</span><b style="font-family:'Geist Mono'">{v}</b></div><div style="height:96px;border-radius:16px;position:relative;overflow:hidden;background:rgba(30,39,46,.08)"><i style="position:absolute;inset:0 auto 0 0;width:{w}%;border-radius:14px;background:{c}" data-growx="{i}" data-dur="1.0"></i></div>'''
c1=f'''<section class="cena cloud" data-dur="3.0" data-camera="aproxima"><div class="camera" style="justify-content:space-between"><div><img class="logo topo" src="marca/logos/mentor-logo-claro.svg" data-in="-1"><div class="t1" style="font-size:96px;margin-top:60px" data-palavras data-in="-0.9" data-ritmo="0.08">Quanto desconto de vale em janeiro?</div></div><div style="margin-top:60px;display:flex;flex-direction:column;gap:24px" data-in="-0.5">
{bar("6% do mínimo de 2026",b2(D26),round(D26/D27*100,1),"#C5CBD3",-0.3,"")}{bar("6% do mínimo de 2027",b2(D27),100,"var(--blue)",0.5,"color:var(--blue);font-weight:600")}<div style="font-size:46px;line-height:1.3;margin-top:20px;font-weight:600">Antes da folha de janeiro, refaço a conta.</div></div><p class="fn" style="margin:0;opacity:1;color:var(--muted-light)" data-in="-0.3">{FONTE}</p></div></section>'''
(D/'p2/video.html').write_text(doc(c1+s2(False,5.6,'data-trans="empurra"')+s3(False,5.0,'data-trans="mascara"')+s4(True,4.5,'data-trans="sobe"')+cta(True,'VALE',T,2.6,200)))
json.dump({"fundo":"cloud","titulo":"Quanto desconto de vale em janeiro?","apoio":"Desconto de 6% sobre o salário mínimo, em reais. Fonte: Lei 7.418/1985 e Decreto 13.219/2026.","previa":{"tipo":"barras","series":[{"rotulo":"2026","valor":D26},{"rotulo":"2027","valor":D27,"destaque":True}]},"chamada":"Arraste para refazer a conta"},open(D/'p2/capa.json','w'),ensure_ascii=False,indent=1)
# ---------- p3 reel (night, Estoque): o mesmo produto cadastrado duas vezes
A_,B_=-12,12; assert A_+B_==0
rc=est('/p3/reel.html')+'''
.vb{margin-top:40px;gap:28px}.tag{margin-top:20px}.chip{display:none}
.cad{display:flex;justify-content:space-between;align-items:center;gap:20px;border-radius:24px;padding:22px 30px;background:rgba(245,246,250,.08);margin-top:26px}
.cad span{font-size:44px;font-weight:600;line-height:1.1}.cad small{display:block;font:600 28px "Geist Mono",monospace;color:#A3AFB8;margin-top:8px}
.cad b{font:800 104px "Saira";line-height:1;white-space:nowrap}
.cad.k b{color:var(--cyan)}
.blue .cad{background:rgba(30,39,46,.16)}.blue .cad small{color:rgba(255,255,255,.85)}.blue .cad.k b{color:var(--night)}
.fl{font:600 34px "Geist Mono",monospace;margin-top:14px;color:#A3AFB8}
'''
cad=lambda n,c,v,i,k='',fr='left': f'<div class="cad {k}" data-in="{i}" data-from="{fr}"><span>{n}<small>cód. {c}</small></span><b>{v}</b></div>'
(D/'p3/reel.html').write_text(pg(rc,f'''
<section class="cena night" data-dur="3.4" data-camera="aproxima"><div class="quadrado livre" style="width:460px;height:460px;left:860px;top:1380px;background:rgba(0,206,201,.10)" data-flutua></div><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-escuro.svg" data-in="-1">
<div class="t1" style="font-size:90px;margin-top:66px" data-palavras data-in="-0.9" data-ritmo="0.06">Está na prateleira. O sistema diz que não.</div>
{cad("Caneta azul cx 50","1021","−12","-0.7")}
{cad("CANETA AZ. CX50","3307","+12","0.5","k")}
<div class="tag" data-in="-0.9">exemplo</div></div></section>
<section class="cena blue" data-dur="3.8" data-trans="empurra" data-camera="desliza"><div class="bigm livre" style="right:-40px;top:1440px" data-in="0" data-flutua>2×</div><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-sobre-azul.svg" data-in="0">
<div class="t2" style="font-size:92px;margin-top:50px" data-palavras data-in="0" data-ritmo="0.06">É o mesmo produto, cadastrado duas vezes.</div>
{cad("A venda baixa no 1021","1021","−12","0.5")}
{cad("A compra entra no 3307","3307","+12","1.1")}
<div class="fala" style="font-size:50px;margin-top:40px;color:var(--night);transform-origin:left center" data-in="1.9" data-from="left" data-pulsa="2.4" data-som="impacto">E o sistema me pede para comprar de novo.</div>
<p class="ap" style="font-size:30px;margin-top:14px;color:rgba(255,255,255,.95)" data-in="0.2">Exemplo. Confira o seu cadastro.</p></div></section>
<section class="cena cloud" data-dur="3.4" data-trans="mascara" data-camera="afasta"><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-claro.svg" data-in="0"><div class="rot" data-in="0" style="margin-top:40px"><span class="marcador acc-bg"></span>Na prática, esta semana</div>
<div class="passos"><div class="p" data-in="0.1" data-from="left"><span class="n">1</span><span>Busco nomes parecidos no cadastro</span></div><div class="p" data-in="0.7" data-from="left"><span class="n">2</span><span>Junto tudo em um código só</span></div><div class="p" data-in="1.3" data-from="left"><span class="n" data-pulsa="2.0">3</span><span>Produto novo só com código de barras</span></div></div></div></section>
{cta(True,'CADASTRO','que eu te mando a planilha que acha produto duplicado.',2.4,160)}'''))
print('ok')
