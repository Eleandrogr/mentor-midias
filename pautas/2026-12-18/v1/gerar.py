import json,re
from pathlib import Path
D=Path('pautas/2026-12-18/v1'); V='pautas/2026-12-17/v1'
est=lambda f: re.search(r'<style>(.*?)</style>',open(V+f).read(),re.S).group(1)
pg=lambda css,b: f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><link rel="stylesheet" href="marca/reel.css"><style>{css}</style></head><body>{b}</body></html>'
# ---------- p1 story
css=est('/p1/story.html')+'''
 .r{white-space:normal !important;font-size:50px !important}
 .m{display:grid;grid-template-columns:1fr 150px 190px;align-items:baseline;gap:18px;font-size:38px;font-weight:600;padding:13px 0;border-bottom:2px solid #E1E5EA}
 .m b{font:600 38px "Geist Mono",monospace;text-align:right}.m span:last-child{text-align:right;color:#5B6670;font-weight:400}
 .m.d{color:var(--blue)}.m.d span:last-child{color:var(--blue);font-weight:600}
 .tt2{display:flex;justify-content:space-between;align-items:baseline;margin-top:16px;font-size:38px;font-weight:600}.tt2 b{font:800 72px "Saira";line-height:1;color:var(--blue);white-space:nowrap}
 .cart{position:absolute;right:-250px;top:560px;width:520px;height:330px;border:34px solid rgba(30,39,46,.12);border-radius:50px;transform:rotate(-12deg)}
'''
ms=[('App de entrega','90','Ana',0),('Site antigo','60','ninguém',1),('Editor de fotos','55','ninguém',1),('Backup na nuvem','35','todos',0)]
li=''.join(f'<div class="m {"d" if d else ""}"><span>{a}</span><b>R$ {v}</b><span>{q}</span></div>' for a,v,q,d in ms)
P=lambda L: ''.join(f'<div class="p"><span class="n">{i}</span><span>{t}</span></div>' for i,t in enumerate(L,1))
(D/'p1/story.html').write_text(pg(css,f'''
<section class="cena blue"><div class="cart livre"></div><div class="camera">
<img class="logo" src="marca/logos/mentor-logo-sobre-azul.svg" style="height:64px;align-self:flex-start">
<div><div class="q">Pago mensalidade de quê?</div><div class="r">Ninguém usa? Eu cancelo.</div></div>
<div><div class="ex"><div class="tt"><span>No cartão da empresa</span><small>exemplo</small></div>{li}
<div class="tt2"><span>Sem uso, em 12 meses</span><b>R$ 1.380</b></div></div>
<div class="ps" style="margin-top:24px">{P(["Abro as 3 últimas faturas","Escrevo quem usa cada mensalidade","Sem uso: vejo a multa e cancelo"])}</div></div>
<div class="resp"><div class="p1">Responda este story com</div><div class="k">FATURA</div><div class="s">e eu te mando a planilha das mensalidades.</div><div class="c">Hoje, 12h15, no feed: contrato assinado pelo celular.</div></div>
</div></section>'''))
# ---------- p2
base=est('/p2/s2.html')+'''
.op{margin-top:38px;display:flex;flex-direction:column;gap:26px}
.op .b{border-radius:24px;padding:28px 32px;background:rgba(245,246,250,.08);border:2px solid rgba(245,246,250,.22);font-size:42px;line-height:1.22}
.op .b b{display:block;font:800 58px "Saira";text-transform:uppercase;line-height:1;margin-bottom:12px}
.op .b.k{border:4px solid var(--cyan)}.op .b.k b{color:var(--cyan)}
.tw{display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:38px}
.tw .b{background:rgba(255,255,255,.16);border-radius:26px;padding:28px 30px;font-size:38px;line-height:1.2;font-weight:600}
.tw .b b{display:block;font:800 210px "Saira";line-height:.9;margin:12px 0 4px}
.tw .b.k{background:#F5F6FA;color:var(--night)}.tw .b.k b{color:var(--blue)}
'''
doc=lambda b: pg(base,b)
def logo(v,i): return f'<img class="logo" src="marca/logos/mentor-logo-{v}.svg" data-in="{i}" style="align-self:flex-start">'
F2='Fonte: MP 2.200-2/2001, art. 10, §§ 1º e 2º.'
F3='Fonte: CPC, art. 784, III e § 4º (Lei 14.620/2023).'
def s2(first,dur,tr):
    o=-0.6 if first else 0.2
    return f'''<section class="cena night" data-dur="{dur}" {tr} data-camera="desliza"><div class="big livre" style="right:20px" data-flutua>§</div><div class="camera" style="justify-content:space-between">{logo("escuro",-1 if first else 0)}
<div><div class="t2" style="font-size:104px" data-palavras data-in="{-0.8 if first else 0}" data-ritmo="0.07">Vale, se os dois aceitam.</div>
<div class="op"><div class="b k" data-in="{o+.2:.1f}" data-from="left" data-pulsa="{o+1.2:.1f}"><b>Plataforma ou gov.br</b>Vale quando as partes aceitam esse meio.</div>
<div class="b" data-in="{o+1.7:.1f}" data-from="left"><b>Certificado ICP-Brasil</b>A lei já presume que a assinatura é verdadeira.</div></div>
<div class="rg" data-in="{o+2.9:.1f}" data-from="left" data-pulsa="{o+3.7:.1f}" data-som="impacto">Por isso, escrevo o aceite no contrato.</div></div>
<p class="fn" style="margin:0;opacity:1;color:#A3AFB8" data-in="{-.3 if first else .4}">{F2}</p></div></section>'''
def s3(first,dur,tr):
    o=-0.5 if first else 0.3
    return f'''<section class="cena blue" data-dur="{dur}" {tr} data-camera="afasta"><div class="quad livre" data-flutua></div><div class="camera" style="justify-content:space-between">{logo("sobre-azul",-1 if first else 0)}
<div><div class="t2" style="font-size:104px" data-palavras data-in="{-0.8 if first else 0}" data-ritmo="0.07">E se ele não pagar?</div>
<p class="ap" style="font-size:44px;margin-top:22px" data-in="{o}">Testemunhas para cobrar por execução:</p>
<div class="tw"><div class="b" data-in="{o+.3:.1f}" data-from="left">No papel<b>2</b>testemunhas assinam</div>
<div class="b k" data-in="{o+1.3:.1f}" data-from="right" data-pulsa="{o+2.1:.1f}" data-som="impacto">No provedor de assinatura<b>0</b>a lei dispensa</div></div>
<div class="cmp" data-in="{o+2.9:.1f}" data-from="left" data-pulsa="{o+3.6:.1f}">O provedor confirma que ninguém mexeu no arquivo.</div></div>
<p class="fn" style="margin:0;color:rgba(255,255,255,.95);opacity:1" data-in="{-.3 if first else .4}">{F3}</p></div></section>'''
passos=[("Escrevo o aceite no contrato","“As partes aceitam a assinatura eletrônica.”"),("Confiro quem assina","Nome, CPF e poder para assinar pela empresa."),("Envio por provedor de assinatura","Foto da assinatura no WhatsApp não é isso."),("Baixo o PDF e o registro","Com data, hora e código de conferência."),("Guardo os 2 na pasta do cliente","E anoto quando o contrato vence.")]
def s4(anim,dur=0,tr=''):
    it=''.join(f'<div class="it" {f"""data-in="{.6+.5*i:.2f}" data-from="left" """ if anim else ""}><span class="n">{i+1}</span><span>{a}<small>{b}</small></span></div>' for i,(a,b) in enumerate(passos))
    return f'''<section class="cena cloud" data-dur="{dur}" {tr} data-camera="desliza"><div class="camera" style="justify-content:space-between"><img class="logo" src="marca/logos/mentor-logo-claro.svg" style="align-self:flex-start"><div><div class="rot"><span class="marcador acc-bg"></span>Na prática, esta semana</div><div class="t2" style="font-size:92px;margin-top:22px" {'data-palavras data-in="0" data-ritmo="0.06"' if anim else ''}>Antes de mandar assinar</div><div class="ck">{it}</div></div><p class="fn" style="margin:0;color:var(--muted-light);opacity:1">Fonte: MP 2.200-2/2001, art. 10; CPC, art. 784, § 4º.</p></div></section>'''
def cta(anim,pal,txt,dur=0,tam=170):
    a=lambda s: s if anim else ''
    return f'''<section class="cena blue" data-dur="{dur}" data-trans="zoom" data-camera="aproxima"><div class="quad livre" style="top:auto;bottom:-120px" {a('data-flutua')}></div><div class="camera"><img src="marca/logos/mentor-logo-sobre-azul.svg" style="height:96px;align-self:flex-start" {a('data-in="0"')}><div class="fala" style="font-size:96px;margin-top:56px" {a('data-palavras data-in="0.05"')}>Comente</div><div class="cta" style="font-size:{tam}px" {a('data-in="0.2" data-from="zoom" data-pulsa="0.9" data-som="impacto"')}>{pal}</div><div class="fala" style="font-size:64px;margin-top:24px" {a('data-palavras data-in="0.35" data-ritmo="0.05"')}>{txt}</div></div></section>'''
T='que eu te mando o checklist do contrato digital.'
(D/'p2/s2.html').write_text(doc(s2(True,5.5,'')));(D/'p2/s3.html').write_text(doc(s3(True,5.5,'')))
(D/'p2/s4.html').write_text(doc(s4(False)));(D/'p2/s5.html').write_text(doc(cta(False,'ASSINATURA',T,0,138)))
bar=lambda r,v,w,c,i,cor: f'''<div style="display:flex;justify-content:space-between;font-size:40px;{cor}"><span>{r}</span><b style="font-family:'Geist Mono'">{v}</b></div><div style="height:70px;border-radius:14px;position:relative;overflow:hidden;background:rgba(30,39,46,.08)"><i style="position:absolute;inset:0 auto 0 0;width:{w}%;border-radius:14px;background:{c}" data-growx="{i}" data-dur="1.0"></i></div>'''
c1=f'''<section class="cena cloud" data-dur="3.0" data-camera="aproxima"><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-claro.svg" data-in="-1"><div class="t1" style="font-size:104px" data-palavras data-in="-0.9" data-ritmo="0.08">Meu cliente assinou pelo celular. Vale?</div><div style="margin-top:50px;display:flex;flex-direction:column;gap:22px" data-in="-0.5">
{bar("Papel, ida e volta","6 dias",100,"#C5CBD3",-0.3,"")}{bar("Pelo celular","1 dia",16.7,"var(--blue)",0.5,"color:var(--blue);font-weight:600")}<div style="font-size:34px;color:var(--muted-light)">Exemplo: tempo até o contrato voltar assinado.</div></div></div></section>'''
(D/'p2/video.html').write_text(doc(c1+s2(False,5.4,'data-trans="empurra"')+s3(False,5.3,'data-trans="mascara"')+s4(True,4.3,'data-trans="sobe"')+cta(True,'ASSINATURA',T,2.6,130)))
json.dump({"fundo":"cloud","titulo":"Meu cliente assinou pelo celular. Vale?","apoio":"Exemplo: dias até o contrato voltar assinado.","previa":{"tipo":"barras","series":[{"rotulo":"Papel, ida e volta","valor":6},{"rotulo":"Pelo celular","valor":1,"destaque":True}],"sufixo":""},"chamada":"Arraste para ver o que a lei pede"},open(D/'p2/capa.json','w'),ensure_ascii=False,indent=1)
# ---------- p3 reel
rc=est('/p3/reel.html')+'''
.gr{display:grid;grid-template-columns:repeat(5,1fr);gap:20px;align-items:end;height:330px;margin-top:28px}
.gr .c{display:flex;flex-direction:column;justify-content:flex-end;height:100%;text-align:center}
.gr .c b{font:600 46px "Geist Mono",monospace;margin-bottom:10px}
.gr .c i{display:block;border-radius:14px 14px 0 0;background:#5D6A75}
.gr .c.k i{height:230px;background:transparent;border:5px dashed var(--cyan);border-bottom:0}.gr .c.k b{color:var(--cyan);font-size:64px}
.tm{display:grid;grid-template-columns:repeat(5,1fr);gap:20px;text-align:center;font:800 54px "Saira";margin-top:12px}.tm .k{color:var(--cyan)}
.vd{display:flex;flex-direction:column;gap:18px;margin-top:40px}
.vd .l{display:grid;grid-template-columns:90px 1fr 70px;gap:18px;align-items:center;font:800 48px "Saira"}
.vd .t{height:56px;position:relative}.vd .t i{position:absolute;inset:0 auto 0 0;border-radius:12px;background:rgba(255,255,255,.5)}.vd .k{color:var(--night)}.vd .k .t i{background:var(--night)}
.vd .l b{font:600 44px "Geist Mono",monospace;text-align:right}
'''
tam=['PP','P','M','G','GG'];sob=[8,5,0,1,10];ven=[4,7,12,11,2]
assert all(12-v==s for v,s in zip(ven,sob)) and sum(sob)==24 and sum(ven)==36
gr=''.join(f'<div class="c {"k" if t=="M" else ""}"><b data-in="{-.6+.2*i:.1f}" {"data-pulsa=1.2 data-som=impacto" if t=="M" else ""}>{s}</b><i {"" if t=="M" else f"""style="height:{s*24}px" data-grow="{-.8+.35*i:.2f}" data-dur="0.8" """}></i></div>' for i,(t,s) in enumerate(zip(tam,sob)))
tl=''.join(f'<span class="{"k" if t=="M" else ""}">{t}</span>' for t in tam)
vd=''.join(f'<div class="l {"k" if t in "MG" else ""}" data-in="{.2+.2*i:.1f}" data-from="left"><span>{t}</span><div class="t"><i style="width:{v/12*100:.1f}%" data-growx="{.3+.25*i:.2f}" data-dur="0.8"></i></div><b>{v}</b></div>' for i,(t,v) in enumerate(zip(tam,ven)))
(D/'p3/reel.html').write_text(pg(rc,f'''
<section class="cena night" data-dur="3.4" data-camera="aproxima"><div class="quadrado livre" style="width:460px;height:460px;left:-220px;top:1280px;background:rgba(0,206,201,.10)" data-flutua></div><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-escuro.svg" data-in="-1">
<div class="t1" style="font-size:108px;line-height:1.04;margin-top:80px" data-palavras data-in="-0.9" data-ritmo="0.07">Sobrou camisa. Cadê a M?</div>
<p class="ap" style="font-size:40px;margin-top:22px;color:#F5F6FA" data-in="-0.7">Exemplo: o que ficou na arara.</p>
<div class="gr">{gr}</div><div class="tm">{tl}</div>
<div class="tot"><b style="width:auto" data-count="24" data-in="-0.5" data-dur="2.4" data-from="left">0</b><span data-in="-0.4">camisas paradas,<br>nenhuma M</span></div></div></section>
<section class="cena blue" data-dur="3.5" data-trans="empurra" data-camera="desliza"><div class="bigm livre" style="right:-60px;top:1240px" data-in="0" data-flutua>M G</div><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-sobre-azul.svg" data-in="0">
<div class="t2" style="font-size:100px;margin-top:70px" data-palavras data-in="0" data-ritmo="0.06">Comprei igual. Vendi diferente.</div>
<p class="ap" style="font-size:40px;margin-top:20px" data-in="0.2">Exemplo: comprei 12 de cada. Vendi:</p>
<div class="vd">{vd}</div>
<div class="fala" style="font-size:56px;margin-top:36px;color:var(--night)" data-in="1.9" data-from="left" data-pulsa="2.5" data-som="impacto">M e G: 23 das 36 vendas.</div></div></section>
<section class="cena cloud" data-dur="3.1" data-trans="mascara" data-camera="afasta"><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-claro.svg" data-in="0"><div class="rot" data-in="0" style="margin-top:40px"><span class="marcador acc-bg"></span>Na prática, antes de repor</div>
<div class="passos"><div class="p" data-in="0.1" data-from="left"><span class="n">1</span><span>Conto a venda por tamanho</span></div><div class="p" data-in="0.7" data-from="left"><span class="n">2</span><span>Reponho primeiro o que acabou</span></div><div class="p" data-in="1.3" data-from="left"><span class="n" data-pulsa="2.1">3</span><span>O que sobra nas pontas vira oferta</span></div></div></div></section>
{cta(True,'GRADE','que eu te mando a planilha da grade por tamanho.',2.0,200)}'''))
