import json,re,datetime as dt
from pathlib import Path
D=Path('pautas/2027-01-03/v1'); V='pautas/2027-01-02/v1'
for s in ('p1','p2','p3'): (D/s).mkdir(parents=True,exist_ok=True)
est=lambda f: re.search(r'<style>(.*?)</style>',open(V+f).read(),re.S).group(1)
pg=lambda css,b: f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><link rel="stylesheet" href="marca/reel.css"><style>{css}</style></head><body>{b}</body></html>'
# ---------- p1 story (blue, Contratos): quando vence o seguro da loja
css=est('/p1/story.html')+'''
 .rel2{display:none}
 .esc{position:absolute;right:-150px;top:600px;width:380px;height:460px;border:30px solid rgba(30,39,46,.12);border-radius:40px 40px 190px 190px}
 .ex .ps .p{font-size:40px}
 .ex .nota{font:600 26px "Geist Mono",monospace;color:#5B6670;margin-top:16px;text-transform:uppercase}
'''
P=lambda L: ''.join(f'<div class="p"><span class="n">{i}</span><span>{t}</span></div>' for i,t in enumerate(L,1))
(D/'p1/story.html').write_text(pg(css,f'''
<section class="cena blue"><div class="esc livre"></div><div class="camera">
<img class="logo" src="marca/logos/mentor-logo-sobre-azul.svg" style="height:64px;align-self:flex-start">
<div><div class="q" style="font-size:96px">Domingo, 3/1. Quando vence o seguro da minha loja?</div></div>
<div><div class="ex"><div class="tt"><span>Olho a apólice hoje</span><small>5 minutos</small></div>
<div class="ps" style="margin-top:22px">{P(["A data de fim da vigência","Valor segurado × estoque e equipamentos de hoje","O que não cobre: franquia e exclusões"])}</div>
<div class="nota">Dúvida? Ligo para o corretor na segunda.</div></div></div>
<div class="resp"><div class="p1">Responda este story com</div><div class="k">SEGURO</div><div class="s">e eu te mando o checklist da apólice.</div><div class="c">Hoje, 12h15, no feed: fornecedor de férias e o meu estoque.</div></div>
</div></section>'''))
# ---------- p2 carrossel (cloud, Estoque): fornecedor em férias coletivas — meu estoque aguenta?
VD,DIAS,EST=4,20,40; PREC=VD*DIAS; FALTA=PREC-EST; AGUENTA=EST//VD
assert (PREC,FALTA,AGUENTA)==(80,40,10)
FX='Valores de exemplo.'
base=est('/p2/s2.html')+'''
 .cx{margin-top:40px;display:flex;flex-direction:column;gap:20px}
 .cx .l{display:flex;justify-content:space-between;align-items:baseline;font-size:42px;font-weight:600;color:#F5F6FA}
 .cx .l b{font:600 46px "Geist Mono",monospace}
 .cx .tr{height:92px;border-radius:16px;background:rgba(245,246,250,.10);position:relative;overflow:hidden}
 .cx .tr i{position:absolute;inset:0 auto 0 0;border-radius:14px}
 .dz{display:grid;grid-template-columns:repeat(20,1fr);gap:6px;margin-top:12px}
 .dz i{height:46px;border-radius:7px;background:var(--cyan)}.dz i.v{background:transparent;border:3px dashed rgba(245,246,250,.45)}
 .dzl{display:flex;justify-content:space-between;font:600 28px "Geist Mono",monospace;color:#A3AFB8;margin-top:8px}
 .eqn{display:flex;flex-direction:column;gap:18px;margin-top:40px}
 .eqn .t{background:rgba(255,255,255,.14);border-radius:22px;padding:22px 28px;display:flex;justify-content:space-between;align-items:baseline;font-size:42px;font-weight:600;color:#fff}
 .eqn .t b{font:600 48px "Geist Mono",monospace;color:#fff}
 .eqn .t.r{background:var(--night)}.eqn .t.r b{font:800 64px "Saira";color:#fff}
 .ct .f{white-space:normal;font-size:46px}
'''
doc=lambda b: pg(base,b)
def logo(v,i): return f'<img class="logo" src="marca/logos/mentor-logo-{v}.svg" data-in="{i}" style="align-self:flex-start">'
def s2(first,dur,tr):
    o=-0.6 if first else 0.2
    dz=''.join(f'<i class="{"" if n<AGUENTA else "v"}" data-in="{o+0.05*n:.2f}" data-from="zoom"></i>' for n in range(DIAS))
    return f'''<section class="cena night" data-dur="{dur}" {tr} data-camera="desliza"><div class="big livre" style="right:-60px;top:auto;bottom:-40px;font-size:340px" data-flutua>20 dias</div><div class="camera" style="justify-content:space-between">{logo("escuro",-1 if first else 0)}
<div><div class="t2" style="font-size:92px" data-palavras data-in="{-0.8 if first else 0}" data-ritmo="0.07">Vendo 4 por dia. Ele volta em 20 dias.</div>
<div class="cx"><div class="l" data-in="{o+.1:.1f}"><span>Preciso até a entrega</span><b>{PREC} peças</b></div><div class="tr"><i style="width:100%;background:rgba(245,246,250,.35)" data-growx="{o+.2:.1f}" data-dur="0.9"></i></div>
<div class="l" data-in="{o+.5:.1f}" style="color:var(--cyan)"><span>Tenho hoje</span><b>{EST} peças</b></div><div class="tr"><i style="width:50%;background:var(--cyan)" data-growx="{o+.6:.1f}" data-dur="0.9"></i></div></div>
<div class="dz">{dz}</div><div class="dzl" data-in="{o+.8:.1f}"><span>dia 1</span><span style="color:var(--cyan)">acaba no dia {AGUENTA}</span><span>dia {DIAS}</span></div>
<div class="cmp" style="border-color:var(--cyan)" data-in="{o+1.9:.1f}" data-from="left" data-pulsa="{o+2.6:.1f}" data-som="impacto">Faltam {FALTA} peças. E 10 dias de prateleira vazia.</div></div>
<p class="fn" style="margin:0;opacity:1;color:#A3AFB8" data-in="{-.3 if first else .4}">{FX} Conta: 4 × 20 = 80; 40 ÷ 4 = 10 dias.</p></div></section>'''
def s3(first,dur,tr):
    o=-0.5 if first else 0.3
    return f'''<section class="cena blue" data-dur="{dur}" {tr} data-camera="afasta"><div class="quad livre" data-flutua></div><div class="camera" style="justify-content:space-between">{logo("sobre-azul",-1 if first else 0)}
<div><div class="t2" style="font-size:96px" data-palavras data-in="{-0.8 if first else 0}" data-ritmo="0.07">A conta que eu faço antes de ele fechar</div>
<div class="eqn"><div class="t" data-in="{o+.2:.1f}" data-from="left"><span>Venda por dia</span><b>4</b></div>
<div class="t" data-in="{o+.6:.1f}" data-from="left"><span>× dias até a próxima entrega</span><b>20</b></div>
<div class="t" data-in="{o+1.0:.1f}" data-from="left"><span>− estoque de hoje</span><b>40</b></div>
<div class="t r" data-in="{o+1.5:.1f}" data-from="zoom" data-pulsa="{o+2.2:.1f}" data-som="impacto"><span>Peço antes</span><b>{FALTA}</b></div></div></div>
<p class="fn" style="margin:0;color:rgba(255,255,255,.95);opacity:1" data-in="{-.3 if first else .4}">{FX} Dias até a entrega = dias fechado + prazo de entrega.</p></div></section>'''
passos=[("Pergunto aos 5 principais fornecedores","Quando fecham e quando volta a entrega."),("Listo os 20 produtos que mais vendo","Com a venda média por dia."),("Faço a conta de cada um","Venda/dia × dias até a entrega − estoque."),("Faço o pedido antes de ele fechar","Com o prazo de entrega confirmado."),("Marco a volta na agenda","E confiro o estoque toda segunda.")]
def s4(anim,dur=0,tr=''):
    it=''.join(f'<div class="it" {f"""data-in="{.6+.5*i:.2f}" data-from="left" """ if anim else ""}><span class="n">{i+1}</span><span>{a}<small>{b}</small></span></div>' for i,(a,b) in enumerate(passos))
    return f'''<section class="cena cloud" data-dur="{dur}" {tr} data-camera="desliza"><div class="camera" style="justify-content:space-between"><img class="logo" src="marca/logos/mentor-logo-claro.svg" style="align-self:flex-start"><div><div class="rot"><span class="marcador acc-bg"></span>Na prática, esta semana</div><div class="t2" style="font-size:96px;margin-top:22px" {'data-palavras data-in="0" data-ritmo="0.06"' if anim else ''}>Antes das férias do fornecedor</div><div class="ck">{it}</div></div><p class="fn" style="margin:0;color:var(--muted-light);opacity:1">Vale para o fornecedor que para em janeiro: férias coletivas, inventário ou fábrica fechada.</p></div></section>'''
def cta(anim,pal,txt,dur=0,tam=170):
    a=lambda s: s if anim else ''
    return f'''<section class="cena blue" data-dur="{dur}" data-trans="zoom" data-camera="aproxima"><div class="quad livre" style="top:auto;bottom:-120px" {a('data-flutua')}></div><div class="camera"><img src="marca/logos/mentor-logo-sobre-azul.svg" style="height:96px;align-self:flex-start" {a('data-in="0"')}><div class="fala" style="font-size:96px;margin-top:56px" {a('data-palavras data-in="0.05"')}>Comente</div><div class="cta" style="font-size:{tam}px" {a('data-in="0.2" data-from="zoom" data-pulsa="0.9" data-som="impacto"')}>{pal}</div><div class="fala" style="font-size:64px;margin-top:24px" {a('data-palavras data-in="0.35" data-ritmo="0.05"')}>{txt}</div></div></section>'''
T='que eu te mando a planilha do estoque até a volta do fornecedor.'
(D/'p2/s2.html').write_text(doc(s2(True,5.4,'')));(D/'p2/s3.html').write_text(doc(s3(True,5.4,'')))
(D/'p2/s4.html').write_text(doc(s4(False)));(D/'p2/s5.html').write_text(doc(cta(False,'FORNECEDOR',T,0,140)))
bar=lambda r,v,w,c,i,cor: f'''<div style="display:flex;justify-content:space-between;font-size:46px;{cor}"><span>{r}</span><b style="font-family:'Geist Mono'">{v}</b></div><div style="height:96px;border-radius:16px;position:relative;overflow:hidden;background:rgba(30,39,46,.08)"><i style="position:absolute;inset:0 auto 0 0;width:{w}%;border-radius:14px;background:{c}" data-growx="{i}" data-dur="1.0"></i></div>'''
c1=f'''<section class="cena cloud" data-dur="3.0" data-camera="aproxima"><div class="camera" style="justify-content:space-between"><div><img class="logo topo" src="marca/logos/mentor-logo-claro.svg" data-in="-1"><div class="t1" style="font-size:96px;margin-top:60px" data-palavras data-in="-0.9" data-ritmo="0.08">Meu fornecedor vai dar férias coletivas. Meu estoque aguenta?</div></div><div style="margin-top:60px;display:flex;flex-direction:column;gap:24px" data-in="-0.5">
{bar("Preciso até a entrega","80 peças",100,"#C5CBD3",-1.2,"")}{bar("Tenho hoje","40 peças",50,"var(--blue)",-0.4,"color:var(--blue);font-weight:600")}<div style="font-size:46px;line-height:1.3;margin-top:20px;font-weight:600">Faço a conta antes de ele fechar.</div></div><p class="fn" style="margin:0;opacity:1;color:var(--muted-light)" data-in="-0.3">{FX}</p></div></section>'''
(D/'p2/video.html').write_text(doc(c1+s2(False,4.6,'data-trans="empurra"')+s3(False,4.2,'data-trans="mascara"')+s4(True,4.5,'data-trans="sobe"')+cta(True,'FORNECEDOR',T,2.6,124)))
json.dump({"fundo":"cloud","titulo":"Meu fornecedor vai dar férias coletivas. Meu estoque aguenta?","apoio":"Vendo 4 por dia e ele volta em 20 dias. Valores de exemplo.","previa":{"tipo":"barras","series":[{"rotulo":"Preciso","valor":80},{"rotulo":"Tenho","valor":40,"destaque":True}],"sufixo":" peças"},"chamada":"Arraste e faça a conta"},open(D/'p2/capa.json','w'),ensure_ascii=False,indent=1)
# ---------- p3 reel (night, Pessoas): contrato de experiência de quem entrou em 1º/12
INI=dt.date(2026,12,1); F1=INI+dt.timedelta(days=44); I2=F1+dt.timedelta(days=1); F2=I2+dt.timedelta(days=44)
assert F1==dt.date(2027,1,14) and F2==dt.date(2027,2,28) and (F2-INI).days+1==90
rc=est('/p3/reel.html')+'''
 .ctr{background:#F5F6FA;color:var(--night);border-radius:28px;padding:28px 36px;margin-top:44px;display:flex;flex-direction:column;gap:12px}
 .ctr .h{font:800 44px "Saira";text-transform:uppercase;line-height:1;display:flex;justify-content:space-between;align-items:baseline}
 .ctr .h small{font:600 26px "Geist Mono",monospace;color:#5B6670}
 .ctr .l{display:flex;justify-content:space-between;align-items:baseline;font-size:40px;border-bottom:2px solid #D8DCE2;padding-bottom:10px}
 .ctr .l b{font:600 44px "Geist Mono",monospace}
 .ctr .l.v{border:0;color:var(--blue);font-weight:600}.ctr .l.v b{border-bottom:4px dashed var(--blue);min-width:220px;text-align:right}
 .tl{display:flex;gap:10px;margin-top:44px}
 .tl .s{flex:1;height:130px;border-radius:18px;display:flex;flex-direction:column;justify-content:center;padding:0 24px;color:#fff;font:800 50px "Saira";text-transform:uppercase;line-height:1}
 .tl .s small{font:600 28px "Geist Mono",monospace;text-transform:none;margin-top:8px}
 .tl .a{background:var(--night)}.tl .b{background:rgba(30,39,46,.45)}
 .tlt{display:flex;justify-content:space-between;font:600 34px "Geist Mono",monospace;margin-top:14px;color:#fff}
'''
fm=lambda d: d.strftime('%d/%m')
(D/'p3/reel.html').write_text(pg(rc,f'''
<section class="cena night" data-dur="3.0" data-camera="aproxima"><div class="quadrado livre" style="width:460px;height:460px;left:860px;top:1380px;background:rgba(0,206,201,.10)" data-flutua></div><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-escuro.svg" data-in="-1">
<div class="t1" style="font-size:90px;margin-top:66px" data-palavras data-in="-0.9" data-ritmo="0.06">Contratei em 1º/12 com 45 dias de experiência. E agora?</div>
<div class="ctr" data-in="-0.7" data-from="left"><div class="h"><span>Contrato de experiência</span><small>CLT</small></div>
<div class="l"><span>Começou em</span><b>{fm(INI)}</b></div><div class="l"><span>1º prazo</span><b>45 dias</b></div>
<div class="l v" data-pulsa="1.6" data-som="impacto"><span>Vence em</span><b>?</b></div></div>
<div class="tag" data-in="-0.9">exemplo</div></div></section>
<section class="cena blue" data-dur="3.8" data-trans="empurra" data-camera="desliza"><div class="bigm livre" style="right:-60px;top:1440px" data-in="0" data-flutua>90</div><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-sobre-azul.svg" data-in="0">
<div class="t2" style="font-size:92px;margin-top:50px" data-palavras data-in="0" data-ritmo="0.06">No máximo 90 dias. E só uma prorrogação.</div>
<div class="tl"><div class="s a" data-in="0.4" data-from="left">45 dias<small>{fm(INI)} a {fm(F1)}</small></div><div class="s b" data-in="1.0" data-from="left">+ 45 dias<small>{fm(I2)} a {fm(F2)}</small></div></div>
<div class="tlt" data-in="0.6"><span>1º prazo vence {fm(F1)}</span><span>limite {fm(F2)}</span></div>
<div class="fala" style="font-size:50px;margin-top:40px;color:var(--night);transform-origin:left center" data-in="1.7" data-from="left" data-pulsa="2.4" data-som="impacto">O 1º prazo vence em 14 de janeiro.</div>
<p class="ap" style="font-size:28px;margin-top:18px;color:rgba(255,255,255,.95)" data-in="0.2">Fonte: CLT (Decreto-Lei 5.452/1943), art. 445, parágrafo único, e art. 451.</p></div></section>
<section class="cena cloud" data-dur="3.4" data-trans="mascara" data-camera="afasta"><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-claro.svg" data-in="0"><div class="rot" data-in="0" style="margin-top:40px"><span class="marcador acc-bg"></span>Na prática, esta semana</div>
<div class="passos"><div class="p" data-in="0.1" data-from="left"><span class="n">1</span><span>Anoto quando vence cada contrato</span></div><div class="p" data-in="0.7" data-from="left"><span class="n">2</span><span>Decido antes se prorrogo, por escrito</span></div><div class="p" data-in="1.3" data-from="left"><span class="n" data-pulsa="2.0">3</span><span>Passou de 90 dias, vira contrato sem prazo</span></div></div></div></section>
{cta(True,'PRAZO','que eu te mando a planilha dos prazos de experiência.',2.4,170)}'''))
print('ok',F1,F2)
