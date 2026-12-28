import json,re
from pathlib import Path
D=Path('pautas/2026-12-29/v1'); V='pautas/2026-12-28/v1'
for s in ('p1','p2','p3'): (D/s).mkdir(parents=True,exist_ok=True)
est=lambda f: re.search(r'<style>(.*?)</style>',open(V+f).read(),re.S).group(1)
pg=lambda css,b: f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><link rel="stylesheet" href="marca/reel.css"><style>{css}</style></head><body>{b}</body></html>'
br=lambda v: 'R$ '+f'{v:,.0f}'.replace(',','.')
nf=lambda v: f'{v:,.0f}'.replace(',','.')
# ---------- p1 story (blue, Estoque): o que não vendeu nada em dezembro
TOT,VEND=120,96; ZERO=TOT-VEND; assert ZERO==24
css=est('/p1/story.html')+'''
 .orc{display:none}
 .cx3{position:absolute;right:-150px;top:660px;width:400px;height:400px;border:30px solid rgba(30,39,46,.12);border-radius:26px}
 .cx3:after{content:"";position:absolute;left:-30px;right:-30px;top:120px;border-top:26px solid rgba(30,39,46,.12)}
'''
P=lambda L: ''.join(f'<div class="p"><span class="n">{i}</span><span>{t}</span></div>' for i,t in enumerate(L,1))
(D/'p1/story.html').write_text(pg(css,f'''
<section class="cena blue"><div class="cx3 livre"></div><div class="camera">
<img class="logo" src="marca/logos/mentor-logo-sobre-azul.svg" style="height:64px;align-self:flex-start">
<div><div class="q" style="font-size:100px">O que não vendeu nada em dezembro?</div></div>
<div><div class="ex"><div class="tt"><span>Meus itens em estoque</span><small>exemplo</small></div>
<div class="ch"><span>Itens no estoque</span><b>{TOT}</b></div>
<div class="rr"><span>Venderam em dezembro</span><b>{VEND}</b></div>
<div class="rr k"><span>Nenhuma venda no mês</span><b>{ZERO}</b><small>Valores de exemplo. Conte os seus.</small></div></div>
<div class="ps" style="margin-top:24px">{P(["Tiro a lista do que não saiu","Ponho na frente ou monto um kit","Não recompro em janeiro"])}</div></div>
<div class="resp"><div class="p1">Responda este story com</div><div class="k">PARADO</div><div class="s">e eu te mando a planilha dos itens sem venda.</div><div class="c">Hoje, 12h15, no feed: o teto do MEI muda em 2027.</div></div>
</div></section>'''))
# ---------- p2 carrossel (cloud, Financeiro): teto do MEI
T26,T20,T27=81000,97200,110000
assert round(T26*1.2)==T20
FAT=90000; EXC=FAT-T26; PEX=EXC/T26*100
assert EXC==9000 and round(PEX,1)==11.1
FONTE='Fonte: gov.br (Min. do Empreendedorismo) e Lei Complementar nº 238/2026.'
base=est('/p2/s2.html')+'''
.iv .l b{font-size:80px}
.iv .bx small{display:block;font:600 26px "Geist Mono";color:#A3AFB8;text-transform:uppercase;margin-top:4px}
.ct .f{font-size:50px}
'''
doc=lambda b: pg(base,b)
def logo(v,i): return f'<img class="logo" src="marca/logos/mentor-logo-{v}.svg" data-in="{i}" style="align-self:flex-start">'
def s2(first,dur,tr):
    o=-0.6 if first else 0.2
    return f'''<section class="cena night" data-dur="{dur}" {tr} data-camera="desliza"><div class="big livre" style="right:-60px;top:1010px;font-size:330px" data-flutua>81 mil</div><div class="camera" style="justify-content:space-between">{logo("escuro",-1 if first else 0)}
<div><div class="t2" style="font-size:92px" data-palavras data-in="{-0.8 if first else 0}" data-ritmo="0.07">Em 2026, o teto do MEI é 81 mil.</div>
<div class="iv"><div class="bx" data-in="{o+.2:.1f}" data-from="left"><div class="l"><span>Teto do MEI<small>faturamento de 2026</small></span><b>{br(T26)}</b></div><div class="tr"><i style="width:{T26/T27*100:.1f}%;background:#5D6A75" data-growx="{o+.3:.1f}" data-dur="0.9"></i></div></div>
<div class="bx" data-in="{o+.8:.1f}" data-from="left"><div class="l"><span>Teto + 20%<small>até aqui, DAS sobre o excesso</small></span><b>{br(T20)}</b></div><div class="tr"><i style="width:{T20/T27*100:.1f}%;background:#5D6A75" data-growx="{o+.9:.1f}" data-dur="0.9"></i></div></div>
<div class="bx d" data-in="{o+1.5:.1f}" data-from="left" data-pulsa="{o+2.3:.1f}" data-som="impacto"><div class="l"><span>Teto do MEI<small>a partir de 2027</small></span><b>{br(T27)}</b></div><div class="tr"><i style="width:100%;background:var(--cyan)" data-growx="{o+1.6:.1f}" data-dur="0.9"></i></div></div></div></div>
<p class="fn" style="margin:0;opacity:1;color:#A3AFB8" data-in="{-.3 if first else .4}">{FONTE}</p></div></section>'''
def s3(first,dur,tr):
    o=-0.5 if first else 0.3
    return f'''<section class="cena blue" data-dur="{dur}" {tr} data-camera="afasta"><div class="quad livre" data-flutua></div><div class="camera" style="justify-content:space-between">{logo("sobre-azul",-1 if first else 0)}
<div><div class="t2" style="font-size:100px" data-palavras data-in="{-0.8 if first else 0}" data-ritmo="0.07">A conta do meu ano</div>
<div class="ct"><div class="f" data-in="{o+.2:.1f}" data-from="left">Faturei: {nf(FAT)}<small>somando tudo de 2026, em reais (exemplo)</small></div>
<div class="f r" data-in="{o+1.0:.1f}" data-from="left">Passei: {nf(EXC)}<small>{nf(FAT)} − {nf(T26)}: {PEX:.0f}% acima, dentro dos 20%</small></div></div>
<div class="res2" data-in="{o+1.8:.1f}" data-from="zoom" data-pulsa="{o+2.5:.1f}" data-som="impacto"><b style="font-size:150px">{nf(EXC)}</b><span>reais com<br>DAS a mais</span></div>
<div class="cmp" style="margin-top:30px" data-in="{o+2.6:.1f}" data-from="left">Acima de {br(T20)}, volta ao início do ano.</div></div>
<p class="fn" style="margin:0;color:rgba(255,255,255,.95);opacity:1" data-in="{-.3 if first else .4}">Valores de exemplo. {FONTE}</p></div></section>'''
passos=[("Somo o que faturei em 2026","Notas, Pix, cartão e dinheiro."),("Comparo com R$ 81 mil","E com R$ 97,2 mil."),("Passei até 20%?","DAS sobre o excesso."),("Passei mais de 20%?","Falo com o contador já."),("Planejo 2027","Teto de R$ 110 mil.")]
def s4(anim,dur=0,tr=''):
    it=''.join(f'<div class="it" {f"""data-in="{.6+.5*i:.2f}" data-from="left" """ if anim else ""}><span class="n">{i+1}</span><span>{a}<small>{b}</small></span></div>' for i,(a,b) in enumerate(passos))
    return f'''<section class="cena cloud" data-dur="{dur}" {tr} data-camera="desliza"><div class="camera" style="justify-content:space-between"><img class="logo" src="marca/logos/mentor-logo-claro.svg" style="align-self:flex-start"><div><div class="rot"><span class="marcador acc-bg"></span>Na prática, esta semana</div><div class="t2" style="font-size:96px;margin-top:22px" {'data-palavras data-in="0" data-ritmo="0.06"' if anim else ''}>Fechei meu ano de MEI?</div><div class="ck">{it}</div></div><p class="fn" style="margin:0;color:var(--muted-light);opacity:1">{FONTE}</p></div></section>'''
def cta(anim,pal,txt,dur=0,tam=170):
    a=lambda s: s if anim else ''
    return f'''<section class="cena blue" data-dur="{dur}" data-trans="zoom" data-camera="aproxima"><div class="quad livre" style="top:auto;bottom:-120px" {a('data-flutua')}></div><div class="camera"><img src="marca/logos/mentor-logo-sobre-azul.svg" style="height:96px;align-self:flex-start" {a('data-in="0"')}><div class="fala" style="font-size:96px;margin-top:56px" {a('data-palavras data-in="0.05"')}>Comente</div><div class="cta" style="font-size:{tam}px" {a('data-in="0.2" data-from="zoom" data-pulsa="0.9" data-som="impacto"')}>{pal}</div><div class="fala" style="font-size:64px;margin-top:24px" {a('data-palavras data-in="0.35" data-ritmo="0.05"')}>{txt}</div></div></section>'''
T='que eu te mando a planilha do faturamento do MEI em 2026.'
(D/'p2/s2.html').write_text(doc(s2(True,5.6,'')));(D/'p2/s3.html').write_text(doc(s3(True,5.2,'')))
(D/'p2/s4.html').write_text(doc(s4(False)));(D/'p2/s5.html').write_text(doc(cta(False,'MEI',T,0,220)))
bar=lambda r,v,w,c,i,cor: f'''<div style="display:flex;justify-content:space-between;font-size:46px;{cor}"><span>{r}</span><b style="font-family:'Geist Mono'">{v}</b></div><div style="height:96px;border-radius:16px;position:relative;overflow:hidden;background:rgba(30,39,46,.08)"><i style="position:absolute;inset:0 auto 0 0;width:{w}%;border-radius:14px;background:{c}" data-growx="{i}" data-dur="1.0"></i></div>'''
c1=f'''<section class="cena cloud" data-dur="3.0" data-camera="aproxima"><div class="camera" style="justify-content:space-between"><div><img class="logo topo" src="marca/logos/mentor-logo-claro.svg" data-in="-1"><div class="t1" style="font-size:96px;margin-top:60px" data-palavras data-in="-0.9" data-ritmo="0.08">Sou MEI. Passei do teto em 2026?</div></div><div style="margin-top:60px;display:flex;flex-direction:column;gap:24px" data-in="-0.5">
{bar("Teto de 2026",br(T26),round(T26/T27*100,1),"#C5CBD3",-0.3,"")}{bar("Teto de 2027",br(T27),100,"var(--blue)",0.5,"color:var(--blue);font-weight:600")}<div style="font-size:46px;line-height:1.3;margin-top:20px;font-weight:600">Antes de janeiro, somo o meu ano.</div></div><p class="fn" style="margin:0;opacity:1;color:var(--muted-light)" data-in="-0.3">{FONTE}</p></div></section>'''
(D/'p2/video.html').write_text(doc(c1+s2(False,5.6,'data-trans="empurra"')+s3(False,5.0,'data-trans="mascara"')+s4(True,4.5,'data-trans="sobe"')+cta(True,'MEI',T,2.6,200)))
json.dump({"fundo":"cloud","titulo":"Sou MEI. Passei do teto em 2026?","apoio":"Teto anual do MEI em reais. Fonte: gov.br e LC nº 238/2026.","previa":{"tipo":"barras","series":[{"rotulo":"2026","valor":T26},{"rotulo":"2027","valor":T27,"destaque":True}]},"chamada":"Arraste para fazer a conta do ano"},open(D/'p2/capa.json','w'),ensure_ascii=False,indent=1)
# ---------- p3 reel (night, Vendas): liquidação de janeiro come a margem — TESTE: CTA visível no quadro 0
PR,CU,DS=100,60,30; SB=PR-CU; PD=PR*(100-DS)//100; SD=PD-CU; NP=SB//SD
assert (SB,PD,SD,NP)==(40,70,10,4)
rc=est('/p3/reel.html')+'''
.vb{margin-top:40px;gap:28px}.tag{margin-top:20px}
.chip{position:absolute;right:150px;top:250px;background:var(--cyan);color:var(--night);border-radius:40px;padding:8px 26px;font:800 34px "Saira";line-height:1;white-space:nowrap}
.chip.az{background:var(--night);color:#F5F6FA}.chip.cl{background:var(--blue);color:#fff}
'''
chip=lambda c='',i='-1': f'<div class="chip {c}" data-in="{i}">Comente DESCONTO</div>'
(D/'p3/reel.html').write_text(pg(rc,f'''
<section class="cena night" data-dur="3.4" data-camera="aproxima"><div class="quadrado livre" style="width:460px;height:460px;left:860px;top:1380px;background:rgba(0,206,201,.10)" data-flutua></div>{chip()}<div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-escuro.svg" data-in="-1">
<div class="t1" style="font-size:90px;margin-top:66px" data-palavras data-in="-0.9" data-ritmo="0.06">Liquidação de janeiro: 30% é pouco?</div>
<div class="vb"><div data-in="-0.8" data-from="left"><div class="l"><span>Preço<small>1 peça</small></span><b>R$ {PR}</b></div><div class="tr"><i style="width:100%;background:#5D6A75" data-growx="-0.7" data-dur="0.9"></i></div></div>
<div data-in="-0.6" data-from="left"><div class="l"><span>Custo<small>o que paguei</small></span><b>R$ {CU}</b></div><div class="tr"><i style="width:{CU/PR*100:.0f}%;background:#5D6A75" data-growx="-0.5" data-dur="0.9"></i></div></div>
<div class="k" data-in="0.3" data-from="left"><div class="l"><span>Sobra para mim<small>sem desconto</small></span><b>R$ {SB}</b></div><div class="tr"><i style="width:{SB/PR*100:.0f}%;background:var(--cyan)" data-growx="0.4" data-dur="0.9"></i></div></div></div>
<div class="tag" data-in="-0.9">valores de exemplo</div></div></section>
<section class="cena blue" data-dur="3.8" data-trans="empurra" data-camera="desliza"><div class="bigm livre" style="right:-40px;top:1440px" data-in="0" data-flutua>R$ {SD}</div>{chip('az','0')}<div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-sobre-azul.svg" data-in="0">
<div class="t2" style="font-size:92px;margin-top:50px" data-palavras data-in="0" data-ritmo="0.06">Com 30% de desconto:</div>
<div class="hb"><div data-in="0.4" data-from="left"><div class="l"><span>Sobra sem desconto</span><b>R$ {SB}</b></div><div class="tr"><i style="width:100%;background:rgba(255,255,255,.55)" data-growx="0.5" data-dur="0.9"></i></div></div>
<div data-in="1.1" data-from="left"><div class="l"><span>Vendo por R$ {PD}, sobra</span><b>R$ {SD}</b></div><div class="tr"><i style="width:{SD/SB*100:.0f}%;background:var(--night)" data-growx="1.2" data-dur="0.9"></i></div></div></div>
<div class="fala" style="font-size:50px;margin-top:40px;color:var(--night);transform-origin:left center" data-in="1.9" data-from="left" data-pulsa="2.4" data-som="impacto">Preciso vender {NP} peças para ganhar o mesmo.</div>
<p class="ap" style="font-size:30px;margin-top:14px;color:rgba(255,255,255,.95)" data-in="0.2">Valores de exemplo. Faça a conta com o seu custo.</p></div></section>
<section class="cena cloud" data-dur="3.4" data-trans="mascara" data-camera="afasta">{chip('cl','0')}<div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-claro.svg" data-in="0"><div class="rot" data-in="0" style="margin-top:40px"><span class="marcador acc-bg"></span>Na prática, esta semana</div>
<div class="passos"><div class="p" data-in="0.1" data-from="left"><span class="n">1</span><span>Preço com desconto − custo</span></div><div class="p" data-in="0.7" data-from="left"><span class="n">2</span><span>Sobrou pouco? Desconto menor</span></div><div class="p" data-in="1.3" data-from="left"><span class="n" data-pulsa="2.0">3</span><span>Desconto forte só no que está parado</span></div></div></div></section>
{cta(True,'DESCONTO','que eu te mando a planilha do desconto que cabe na margem.',2.4,160)}'''))
print('ok')
