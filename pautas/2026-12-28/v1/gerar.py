import json,re
from pathlib import Path
D=Path('pautas/2026-12-28/v1'); V='pautas/2026-12-27/v1'
for s in ('p1','p2','p3'): (D/s).mkdir(parents=True,exist_ok=True)
est=lambda f: re.search(r'<style>(.*?)</style>',open(V+f).read(),re.S).group(1)
pg=lambda css,b: f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><link rel="stylesheet" href="marca/reel.css"><style>{css}</style></head><body>{b}</body></html>'
br=lambda v: 'R$ '+f'{v:,.0f}'.replace(',','.')
nf=lambda v: f'{v:,.0f}'.replace(',','.')
# ---------- p1 story (blue, Vendas): orçamentos sem resposta
ENV,FEC=30,12; SEM=ENV-FEC; assert SEM==18
css=est('/p1/story.html')+'''
 .chq{display:none}
 .orc{position:absolute;right:-170px;top:640px;width:420px;height:540px;border:30px solid rgba(30,39,46,.12);border-radius:26px}
 .orc:after{content:"";position:absolute;left:50px;right:50px;top:90px;height:150px;border-top:16px solid rgba(30,39,46,.12);border-bottom:16px solid rgba(30,39,46,.12)}
 .ch{display:flex;justify-content:space-between;align-items:baseline;margin-top:14px;padding:16px 0;border-bottom:2px dashed #C5CBD3}
 .ch span{font:600 38px "Geist",sans-serif;color:#5B6670}.ch b{font:800 72px "Saira";line-height:1;white-space:nowrap}
 .rr{display:grid;grid-template-columns:1fr auto;gap:18px;align-items:baseline;margin-top:16px;font-size:38px;font-weight:600}
 .rr b{font:800 72px "Saira";text-transform:uppercase;line-height:1;white-space:nowrap}
 .rr.k b{color:var(--blue)}
 .rr small{grid-column:1/3;font:600 26px "Geist Mono",monospace;color:#5B6670;margin-top:-8px}
'''
P=lambda L: ''.join(f'<div class="p"><span class="n">{i}</span><span>{t}</span></div>' for i,t in enumerate(L,1))
(D/'p1/story.html').write_text(pg(css,f'''
<section class="cena blue"><div class="orc livre"></div><div class="camera">
<img class="logo" src="marca/logos/mentor-logo-sobre-azul.svg" style="height:64px;align-self:flex-start">
<div><div class="q" style="font-size:100px">Quem não respondeu meu orçamento?</div></div>
<div><div class="ex"><div class="tt"><span>Meus orçamentos de dezembro</span><small>exemplo</small></div>
<div class="ch"><span>Enviados</span><b>{ENV}</b></div>
<div class="rr"><span>Fecharam</span><b>{FEC}</b></div>
<div class="rr k"><span>Sem resposta até hoje</span><b>{SEM}</b><small>Valores de exemplo. Conte os seus.</small></div></div>
<div class="ps" style="margin-top:24px">{P(["Listo quem não respondeu","Mando uma mensagem até sexta","Anoto o motivo de quem disse não"])}</div></div>
<div class="resp"><div class="p1">Responda este story com</div><div class="k">ORÇAMENTO</div><div class="s">e eu te mando a planilha dos orçamentos em aberto.</div><div class="c">Hoje, 12h15, no feed: o salário mínimo muda em janeiro.</div></div>
</div></section>'''))
# ---------- p2 carrossel (cloud, Pessoas): salário mínimo de 2027
S26,S27=1621,1743; DIF=S27-S26; PCT=DIF/S26*100
assert DIF==122 and round(PCT,2)==7.53
N=3; F26,F27=N*S26,N*S27; FD=F27-F26; ANO=FD*13
assert (F26,F27,FD,ANO)==(4863,5229,366,4758)
pc=lambda v,d=2: f'{v:.{d}f}'.replace('.',',')
FONTE='Fonte: Decreto nº 13.219/2026 (Planalto).'
base=est('/p2/s2.html')+'''
.iv .l b{font-size:84px}
.iv .bx small{display:block;font:600 26px "Geist Mono";color:#A3AFB8;text-transform:uppercase;margin-top:4px}
'''
doc=lambda b: pg(base,b)
def logo(v,i): return f'<img class="logo" src="marca/logos/mentor-logo-{v}.svg" data-in="{i}" style="align-self:flex-start">'
def s2(first,dur,tr):
    o=-0.6 if first else 0.2
    w=S26/S27*100
    return f'''<section class="cena night" data-dur="{dur}" {tr} data-camera="desliza"><div class="big livre" style="right:-60px;top:1010px;font-size:330px" data-flutua>+{DIF}</div><div class="camera" style="justify-content:space-between">{logo("escuro",-1 if first else 0)}
<div><div class="t2" style="font-size:92px" data-palavras data-in="{-0.8 if first else 0}" data-ritmo="0.07">Em 1º de janeiro, o mínimo muda.</div>
<div class="iv"><div class="bx" data-in="{o+.2:.1f}" data-from="left"><div class="l"><span>Salário mínimo<small>2026</small></span><b>{br(S26)}</b></div><div class="tr"><i style="width:{w:.1f}%;background:#5D6A75" data-growx="{o+.3:.1f}" data-dur="0.9"></i></div></div>
<div class="bx d" data-in="{o+1.0:.1f}" data-from="left" data-pulsa="{o+1.8:.1f}" data-som="impacto"><div class="l"><span>Salário mínimo<small>a partir de 1º/01/2027</small></span><b>{br(S27)}</b></div><div class="tr"><i style="width:100%;background:var(--cyan)" data-growx="{o+1.1:.1f}" data-dur="0.9"></i></div></div></div>
<div class="rg" style="font-size:42px;margin-top:30px" data-in="{o+2.4:.1f}" data-from="left">+{br(DIF)} por mês, alta de {pc(PCT)}%.</div></div>
<p class="fn" style="margin:0;opacity:1;color:#A3AFB8" data-in="{-.3 if first else .4}">{FONTE} 2026: Decreto nº 12.797/2025.</p></div></section>'''
def s3(first,dur,tr):
    o=-0.5 if first else 0.3
    return f'''<section class="cena blue" data-dur="{dur}" {tr} data-camera="afasta"><div class="quad livre" data-flutua></div><div class="camera" style="justify-content:space-between">{logo("sobre-azul",-1 if first else 0)}
<div><div class="t2" style="font-size:100px" data-palavras data-in="{-0.8 if first else 0}" data-ritmo="0.07">A conta da minha folha</div>
<div class="ct"><div class="f" data-in="{o+.2:.1f}" data-from="left">Hoje: {N} × {nf(S26)} = {nf(F26)}<small>{N} pessoas no mínimo, em reais (exemplo)</small></div>
<div class="f r" data-in="{o+1.0:.1f}" data-from="left">Janeiro: {N} × {nf(S27)} = {nf(F27)}<small>mesma equipe, salário novo</small></div></div>
<div class="res2" data-in="{o+1.8:.1f}" data-from="zoom" data-pulsa="{o+2.5:.1f}" data-som="impacto"><b>+{nf(FD)}</b><span>reais por mês,<br>fora encargos</span></div>
<div class="cmp" style="margin-top:30px" data-in="{o+2.6:.1f}" data-from="left">Com o 13º, {br(ANO)} a mais em 2027.</div></div>
<p class="fn" style="margin:0;color:rgba(255,255,255,.95);opacity:1" data-in="{-.3 if first else .4}">Valores de exemplo. {FONTE}</p></div></section>'''
passos=[("Listo quem ganha o mínimo","E quem ganha perto dele."),("Confiro o piso da categoria","A convenção pode pagar mais."),("Ajusto o salário de janeiro",f"Já com {br(S27)}."),("Separo a diferença no caixa",f"No exemplo, {br(FD)} por mês."),("Aviso o contador","Antes de fechar a folha.")]
def s4(anim,dur=0,tr=''):
    it=''.join(f'<div class="it" {f"""data-in="{.6+.5*i:.2f}" data-from="left" """ if anim else ""}><span class="n">{i+1}</span><span>{a}<small>{b}</small></span></div>' for i,(a,b) in enumerate(passos))
    return f'''<section class="cena cloud" data-dur="{dur}" {tr} data-camera="desliza"><div class="camera" style="justify-content:space-between"><img class="logo" src="marca/logos/mentor-logo-claro.svg" style="align-self:flex-start"><div><div class="rot"><span class="marcador acc-bg"></span>Na prática, esta semana</div><div class="t2" style="font-size:96px;margin-top:22px" {'data-palavras data-in="0" data-ritmo="0.06"' if anim else ''}>Minha folha está pronta?</div><div class="ck">{it}</div></div><p class="fn" style="margin:0;color:var(--muted-light);opacity:1">{FONTE}</p></div></section>'''
def cta(anim,pal,txt,dur=0,tam=170):
    a=lambda s: s if anim else ''
    return f'''<section class="cena blue" data-dur="{dur}" data-trans="zoom" data-camera="aproxima"><div class="quad livre" style="top:auto;bottom:-120px" {a('data-flutua')}></div><div class="camera"><img src="marca/logos/mentor-logo-sobre-azul.svg" style="height:96px;align-self:flex-start" {a('data-in="0"')}><div class="fala" style="font-size:96px;margin-top:56px" {a('data-palavras data-in="0.05"')}>Comente</div><div class="cta" style="font-size:{tam}px" {a('data-in="0.2" data-from="zoom" data-pulsa="0.9" data-som="impacto"')}>{pal}</div><div class="fala" style="font-size:64px;margin-top:24px" {a('data-palavras data-in="0.35" data-ritmo="0.05"')}>{txt}</div></div></section>'''
T='que eu te mando a planilha da folha com o mínimo de 2027.'
(D/'p2/s2.html').write_text(doc(s2(True,5.5,'')));(D/'p2/s3.html').write_text(doc(s3(True,5.2,'')))
(D/'p2/s4.html').write_text(doc(s4(False)));(D/'p2/s5.html').write_text(doc(cta(False,'MÍNIMO',T,0,190)))
bar=lambda r,v,w,c,i,cor: f'''<div style="display:flex;justify-content:space-between;font-size:46px;{cor}"><span>{r}</span><b style="font-family:'Geist Mono'">{v}</b></div><div style="height:96px;border-radius:16px;position:relative;overflow:hidden;background:rgba(30,39,46,.08)"><i style="position:absolute;inset:0 auto 0 0;width:{w}%;border-radius:14px;background:{c}" data-growx="{i}" data-dur="1.0"></i></div>'''
c1=f'''<section class="cena cloud" data-dur="3.0" data-camera="aproxima"><div class="camera" style="justify-content:space-between"><div><img class="logo topo" src="marca/logos/mentor-logo-claro.svg" data-in="-1"><div class="t1" style="font-size:96px;margin-top:60px" data-palavras data-in="-0.9" data-ritmo="0.08">Pago salário mínimo. O que muda em janeiro?</div></div><div style="margin-top:60px;display:flex;flex-direction:column;gap:24px" data-in="-0.5">
{bar("Mínimo de 2026",br(S26),round(S26/S27*100,1),"#C5CBD3",-0.3,"")}{bar("Mínimo de 2027",br(S27),100,"var(--blue)",0.5,"color:var(--blue);font-weight:600")}<div style="font-size:46px;line-height:1.3;margin-top:20px;font-weight:600">A folha de janeiro já sai com o valor novo.</div></div><p class="fn" style="margin:0;opacity:1;color:var(--muted-light)" data-in="-0.3">{FONTE}</p></div></section>'''
(D/'p2/video.html').write_text(doc(c1+s2(False,5.4,'data-trans="empurra"')+s3(False,5.0,'data-trans="mascara"')+s4(True,4.5,'data-trans="sobe"')+cta(True,'MÍNIMO',T,2.6,170)))
json.dump({"fundo":"cloud","titulo":"Pago salário mínimo. O que muda em janeiro?","apoio":"Mínimo mensal em reais. Fonte: Decretos 12.797/2025 e 13.219/2026.","previa":{"tipo":"barras","series":[{"rotulo":"2026","valor":S26},{"rotulo":"2027","valor":S27,"destaque":True}]},"chamada":"Arraste para ver a conta da folha"},open(D/'p2/capa.json','w'),ensure_ascii=False,indent=1)
# ---------- p3 reel (night, Estoque): compra de janeiro pelo janeiro passado
DEZ,JAN,TEM=200,90,30; SOBRA=DEZ-JAN; COMPRO=JAN-TEM
assert SOBRA==110 and COMPRO==60
rc=est('/p3/reel.html')+'''
.vb{margin-top:60px;display:flex;flex-direction:column;gap:40px}
.vb .l{display:flex;justify-content:space-between;align-items:baseline;font-size:46px;font-weight:600}
.vb .l b{font:800 104px "Saira";line-height:1;white-space:nowrap}
.vb .l small{display:block;font:600 28px "Geist Mono",monospace;color:#A3AFB8;text-transform:uppercase;margin-top:6px}
.vb .tr{height:90px;border-radius:18px;position:relative;overflow:hidden;background:rgba(245,246,250,.08);margin-top:12px}
.vb .tr i{position:absolute;inset:0 auto 0 0;border-radius:18px}
.vb .k .l b{color:var(--cyan)}
.tag{font:600 28px "Geist Mono",monospace;color:#A3AFB8;text-transform:uppercase;margin-top:34px}
.hb{margin-top:46px;display:flex;flex-direction:column;gap:34px}
.hb .l{display:flex;justify-content:space-between;align-items:baseline;font-size:44px;font-weight:600}
.hb .l b{font:800 96px "Saira";line-height:1}
.hb .tr{height:70px;border-radius:16px;position:relative;overflow:hidden;background:rgba(30,39,46,.14);margin-top:10px}
.hb .tr i{position:absolute;inset:0 auto 0 0;border-radius:16px}
'''
(D/'p3/reel.html').write_text(pg(rc,f'''
<section class="cena night" data-dur="3.4" data-camera="aproxima"><div class="quadrado livre" style="width:460px;height:460px;left:860px;top:1380px;background:rgba(0,206,201,.10)" data-flutua></div><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-escuro.svg" data-in="-1">
<div class="t1" style="font-size:96px;margin-top:36px" data-palavras data-in="-0.9" data-ritmo="0.06">Dezembro vendeu muito. Repito a compra?</div>
<div class="vb"><div class="k" data-in="-0.8" data-from="left"><div class="l"><span>Dezembro de 2026<small>unidades vendidas</small></span><b>{DEZ}</b></div><div class="tr"><i style="width:100%;background:var(--cyan)" data-growx="-0.7" data-dur="0.9"></i></div></div>
<div data-in="-0.6" data-from="left"><div class="l"><span>Janeiro de 2026<small>unidades vendidas</small></span><b>{JAN}</b></div><div class="tr"><i style="width:{JAN/DEZ*100:.1f}%;background:#5D6A75" data-growx="-0.5" data-dur="0.9"></i></div></div></div>
<div class="tag" data-in="-0.9">1 item · valores de exemplo</div>
<div class="sm" data-in="1.5" data-from="left" data-pulsa="2.1" data-som="impacto">Janeiro <b>não é dezembro.</b></div></div></section>
<section class="cena blue" data-dur="3.8" data-trans="empurra" data-camera="desliza"><div class="bigm livre" style="right:-40px;top:1440px" data-in="0" data-flutua>{SOBRA}</div><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-sobre-azul.svg" data-in="0">
<div class="t2" style="font-size:92px;margin-top:50px" data-palavras data-in="0" data-ritmo="0.06">Se eu compro igual a dezembro:</div>
<div class="hb"><div data-in="0.4" data-from="left"><div class="l"><span>Compro</span><b>{DEZ}</b></div><div class="tr"><i style="width:100%;background:rgba(255,255,255,.55)" data-growx="0.5" data-dur="0.9"></i></div></div>
<div data-in="1.1" data-from="left"><div class="l"><span>Vendo em janeiro</span><b>{JAN}</b></div><div class="tr"><i style="width:{JAN/DEZ*100:.1f}%;background:var(--night)" data-growx="1.2" data-dur="0.9"></i></div></div></div>
<div class="fala" style="font-size:50px;margin-top:40px;color:var(--night);transform-origin:left center" data-in="1.9" data-from="left" data-pulsa="2.4" data-som="impacto">Sobram {SOBRA} parados na prateleira.</div>
<p class="ap" style="font-size:30px;margin-top:14px;color:rgba(255,255,255,.95)" data-in="0.2">Valores de exemplo. Faça a conta com o seu estoque.</p></div></section>
<section class="cena cloud" data-dur="3.4" data-trans="mascara" data-camera="afasta"><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-claro.svg" data-in="0"><div class="rot" data-in="0" style="margin-top:40px"><span class="marcador acc-bg"></span>Na prática, esta semana</div>
<div class="passos"><div class="p" data-in="0.1" data-from="left"><span class="n">1</span><span>Vejo quanto vendi no janeiro passado</span></div><div class="p" data-in="0.7" data-from="left"><span class="n">2</span><span>Desconto o que já tenho: {JAN} − {TEM}</span></div><div class="p" data-in="1.3" data-from="left"><span class="n" data-pulsa="2.0">3</span><span>Compro só a diferença: {COMPRO}</span></div></div></div></section>
{cta(True,'COMPRA','que eu te mando a planilha da compra de janeiro.',2.2,170)}'''))
print('ok')
