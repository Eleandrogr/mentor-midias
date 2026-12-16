import json,re
from pathlib import Path
D=Path('pautas/2026-12-17/v1'); V='pautas/2026-12-16/v1'
est=lambda f: re.search(r'<style>(.*?)</style>',open(V+f).read(),re.S).group(1)
# ---------- p1 story
css=est('/p1/story.html')+'''
 .rel{position:absolute;right:-210px;top:590px;width:440px;height:440px;border:34px solid rgba(30,39,46,.12);border-radius:50%}
 .h{display:grid;grid-template-columns:270px 1fr 170px;align-items:center;gap:22px;margin-top:20px;font-size:38px;font-weight:600;white-space:nowrap}
 .h .tr{height:54px;border-radius:12px;background:#E1E5EA;position:relative;overflow:hidden}.h .tr i{position:absolute;top:0;bottom:0;border-radius:12px;background:#AEB7C1}
 .h b{font:600 38px "Geist Mono",monospace;text-align:right}.h.d{color:var(--blue)}.h.d .tr i{background:var(--blue)}
 .h .fx{font:600 32px "Geist Mono",monospace;color:#5B6670;display:flex;align-items:center;justify-content:center;height:100%}
'''
def hr(dia,a,f,txt,c=''):
    bar=f'<i style="left:{(a-8)/12*100:.1f}%;width:{(f-a)/12*100:.1f}%"></i>' if f else '<div class="fx">fechado</div>'
    return f'<div class="h {c}"><span>{dia}</span><div class="tr">{bar}</div><b>{txt}</b></div>'
story=f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><link rel="stylesheet" href="marca/reel.css"><style>{css}</style></head><body>
<section class="cena blue"><div class="rel livre"></div><div class="camera">
<img class="logo" src="marca/logos/mentor-logo-sobre-azul.svg" style="height:64px;align-self:flex-start">
<div><div class="q">Dia 24, eu fecho que horas?</div><div class="r">Meu cliente já sabe?</div></div>
<div><div class="ex"><div class="tt"><span>Horário da loja</span><small>exemplo</small></div>
{hr("24/12 qui",9,17,"9h–17h","d")}{hr("25/12 sex",0,0,"–")}{hr("26/12 sáb",9,18,"9h–18h")}{hr("31/12 qui",9,16,"9h–16h","d")}</div>
<div class="ps" style="margin-top:26px"><div class="p"><span class="n">1</span><span>Fecho o horário com a equipe hoje</span></div><div class="p"><span class="n">2</span><span>Mudo no Google e no Instagram</span></div><div class="p"><span class="n">3</span><span>Aviso no WhatsApp e na porta da loja</span></div></div></div>
<div class="resp"><div class="p1">Responda este story com</div><div class="k">HORÁRIO</div><div class="s">e eu te mando o cartaz e as mensagens prontas.</div><div class="c">Hoje, 12h15, no feed: funcionário quer vender as férias.</div></div>
</div></section></body></html>'''
(D/'p1/story.html').write_text(story)
# ---------- p2
base=est('/p2/s2.html')+'''
.ms{display:grid;grid-template-columns:repeat(12,1fr);gap:10px;margin-top:40px}
.ms i{height:120px;border-radius:12px;background:rgba(245,246,250,.22);display:block}
.ms i.k{background:var(--cyan)}
.dt{display:grid;grid-template-columns:1fr auto;gap:14px 20px;margin-top:26px;font-size:42px;font-weight:600;align-items:baseline}
.dt b{font:600 46px "Geist Mono",monospace}.dt .c{color:var(--cyan)}
.et .l{font-size:40px}.et .l b{white-space:nowrap}
.cmp{margin-top:26px;font-size:44px;font-weight:600;border-left:8px solid var(--night);padding-left:26px;line-height:1.25}
'''
def doc(b): return f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><link rel="stylesheet" href="marca/reel.css"><style>{base}</style></head><body>{b}</body></html>'
def logo(v,i): return f'<img class="logo" src="marca/logos/mentor-logo-{v}.svg" data-in="{i}" style="align-self:flex-start">'
def s2(first,dur,trans):
    o=-0.6 if first else 0.2
    cel=''.join(f'<i class="{"k" if k==11 else ""}" data-in="{o+.07*k:.2f}" data-from="zoom" {f"""data-pulsa="{o+2.0:.1f}" """ if k==11 else ""}></i>' for k in range(12))
    return f'''<section class="cena night" data-dur="{dur}" {trans} data-camera="desliza"><div class="big livre" data-flutua>1/3</div><div class="camera" style="justify-content:space-between">{logo("escuro",-1 if first else 0)}
<div><div class="t2" style="font-size:100px" data-palavras data-in="{-0.8 if first else 0}" data-ritmo="0.07">Pediu no prazo? A escolha é dele.</div>
<div class="ms">{cel}</div>
<div class="dt"><span data-in="{o+.9:.1f}" data-from="left">Entrou em (exemplo)</span><b data-in="{o+.9:.1f}" data-from="right">10/02/2026</b><span data-in="{o+1.5:.1f}" data-from="left">O ano fecha em</span><b data-in="{o+1.5:.1f}" data-from="right">09/02/2027</b><span class="c" data-in="{o+2.1:.1f}" data-from="left">Pode pedir até</span><b class="c" data-in="{o+2.1:.1f}" data-from="right" data-pulsa="{o+2.6:.1f}">25/01/2027</b></div>
<div class="rg" data-in="{o+2.9:.1f}" data-from="left">Até 1/3 das férias. Prazo: 15 dias antes de o ano fechar.</div>
<p class="ap" style="font-size:42px;margin-top:24px;color:#F5F6FA;font-weight:600" data-in="{o+3.6:.1f}" data-pulsa="{o+3.9:.1f}" data-som="impacto">E eu não posso obrigar ninguém a vender.</p></div>
<p class="fn" style="margin:0;opacity:1;color:#A3AFB8" data-in="{-.3 if first else .4}">Fonte: CLT, art. 143, caput e § 1º.</p></div></section>'''
def s3(first,dur,trans):
    o=-0.5 if first else 0.3
    L=[("Férias de 20 dias","R$ 2.000"),("10 dias vendidos","R$ 1.000"),("1/3 de férias","R$ 1.000"),("10 dias trabalhados","R$ 1.000")]
    li=''.join(f'<div class="l" data-in="{o+.2+.6*i:.1f}" data-from="left"><span>{a}</span><b>{b}</b></div>' for i,(a,b) in enumerate(L))
    return f'''<section class="cena blue" data-dur="{dur}" {trans} data-camera="afasta"><div class="quad livre" data-flutua></div><div class="camera" style="justify-content:space-between">{logo("sobre-azul",-1 if first else 0)}
<div><div class="t2" style="font-size:98px" data-palavras data-in="{-0.8 if first else 0}" data-ritmo="0.07">Cabe no caixa do mês?</div>
<div class="et" data-in="{o}" data-from="down">{li}
<div class="l v" data-in="{o+2.6:.1f}" data-from="left" data-pulsa="{o+3.0:.1f}"><span>Vendeu 10 dias</span><b style="color:var(--blue)">R$ 5.000</b></div></div>
<div class="cmp" data-in="{o+3.3:.1f}" data-from="left" data-pulsa="{o+3.7:.1f}">Se descansar os 30 dias: R$ 4.000.</div></div>
<p class="fn" style="margin:0;color:rgba(255,255,255,.95);opacity:1" data-in="{-.3 if first else .4}">Exemplo: salário de R$ 3.000, antes de descontos e encargos.<br>Fonte: CLT, art. 143; Constituição, art. 7º, XVII.</p></div></section>'''
passos=[("Vejo a data de entrada de cada um","O ano fecha 1 dia antes de completar 12 meses."),("Quero o pedido por escrito","Até 15 dias antes de o ano fechar."),("Confiro o limite","1/3 das férias: 10 dias de 30."),("Somo tudo no caixa do mês","Férias, abono, 1/3 e os dias trabalhados."),("Pago até 2 dias antes das férias","Férias e abono juntos.")]
def s4(anim,dur=0,trans=''):
    it=''.join(f'<div class="it" {f"""data-in="{.6+.5*i:.2f}" data-from="left" """ if anim else ""}><span class="n">{i+1}</span><span>{a}<small>{b}</small></span></div>' for i,(a,b) in enumerate(passos))
    return f'''<section class="cena cloud" data-dur="{dur}" {trans} data-camera="desliza"><div class="camera" style="justify-content:space-between"><img class="logo" src="marca/logos/mentor-logo-claro.svg" style="align-self:flex-start"><div><div class="rot"><span class="marcador acc-bg"></span>Na prática, esta semana</div><div class="t2" style="font-size:92px;margin-top:22px" {'data-palavras data-in="0" data-ritmo="0.06"' if anim else ''}>Antes de dizer sim ou não</div><div class="ck">{it}</div></div><p class="fn" style="margin:0;color:var(--muted-light);opacity:1">Fonte: CLT, arts. 143 e 145.</p></div></section>'''
def cta(anim,pal,txt,dur=0,tam=170):
    a=lambda s: s if anim else ''
    return f'''<section class="cena blue" data-dur="{dur}" data-trans="zoom" data-camera="aproxima"><div class="quad livre" style="top:auto;bottom:-120px" {a('data-flutua')}></div><div class="camera"><img src="marca/logos/mentor-logo-sobre-azul.svg" style="height:96px;align-self:flex-start" {a('data-in="0"')}><div class="fala" style="font-size:96px;margin-top:56px" {a('data-palavras data-in="0.05"')}>Comente</div><div class="cta" style="font-size:{tam}px" {a('data-in="0.2" data-from="zoom" data-pulsa="0.9" data-som="impacto"')}>{pal}</div><div class="fala" style="font-size:64px;margin-top:24px" {a('data-palavras data-in="0.35" data-ritmo="0.05"')}>{txt}</div></div></section>'''
T='que eu te mando a planilha da venda de férias.'
(D/'p2/s2.html').write_text(doc(s2(True,5.5,'')));(D/'p2/s3.html').write_text(doc(s3(True,5.5,'')))
(D/'p2/s4.html').write_text(doc(s4(False)));(D/'p2/s5.html').write_text(doc(cta(False,'ABONO',T,0,220)))
bar=lambda r,v,w,c,i,cor: f'''<div style="display:flex;justify-content:space-between;font-size:40px;{cor}"><span>{r}</span><b style="font-family:'Geist Mono'">{v}</b></div><div style="height:70px;border-radius:14px;position:relative;overflow:hidden;background:rgba(30,39,46,.08)"><i style="position:absolute;inset:0 auto 0 0;width:{w}%;border-radius:14px;background:{c}" data-growx="{i}" data-dur="1.0"></i></div>'''
c1=f'''<section class="cena cloud" data-dur="3.0" data-camera="aproxima"><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-claro.svg" data-in="-1"><div class="t1" style="font-size:104px" data-palavras data-in="-0.9" data-ritmo="0.08">Meu funcionário quer vender as férias. Posso negar?</div><div style="margin-top:50px;display:flex;flex-direction:column;gap:22px" data-in="-0.5">
{bar("Descansa 30 dias","R$ 4.000",80,"#C5CBD3",-0.3,"")}{bar("Vende 10 dias","R$ 5.000",100,"var(--blue)",0.5,"color:var(--blue);font-weight:600")}<div style="font-size:34px;color:var(--muted-light)">Exemplo: o que sai do caixa, salário de R$ 3.000.</div></div></div></section>'''
(D/'p2/video.html').write_text(doc(c1+s2(False,5.6,'data-trans="empurra"')+s3(False,5.4,'data-trans="mascara"')+s4(True,4.3,'data-trans="sobe"')+cta(True,'ABONO',T,2.6,220)))
json.dump({"fundo":"cloud","titulo":"Meu funcionário quer vender as férias. Posso negar?","apoio":"Exemplo: quanto sai do caixa, em R$.","previa":{"tipo":"barras","series":[{"rotulo":"Descansa 30 dias","valor":4000},{"rotulo":"Vende 10 dias","valor":5000,"destaque":True}],"sufixo":""},"chamada":"Arraste para ver o prazo e a conta"},open(D/'p2/capa.json','w'),ensure_ascii=False,indent=1)
# ---------- p3 reel curto (teste 5/5)
rc=est('/p3/reel.html')+'''
.esc{display:grid;grid-template-columns:repeat(6,1fr);gap:16px;align-items:end;height:330px;margin-top:34px}
.esc .c{display:flex;flex-direction:column;justify-content:flex-end;height:100%;text-align:center}
.esc .c b{font:600 36px "Geist Mono",monospace;margin-bottom:10px}
.esc .c i{display:block;border-radius:12px 12px 0 0;background:#5D6A75}.esc .c.k i{background:var(--cyan)}.esc .c.k b{color:var(--cyan)}
.eix{display:grid;grid-template-columns:repeat(6,1fr);gap:16px;text-align:center;font:600 30px "Geist Mono",monospace;color:#A3AFB8;margin-top:10px}
.tot{display:flex;align-items:baseline;gap:24px;margin-top:26px}.tot b{font:800 170px "Saira";line-height:.85;color:var(--cyan);white-space:nowrap;width:600px}.tot span{font-size:40px;font-weight:600;line-height:1.1}
'''
tx=[40,80,120,160,200,240]
col=''.join(f'<div class="c {"k" if i>3 else ""}"><b data-in="{-.5+.3*i:.1f}" data-from="down">{v}</b><i style="height:{v}px" data-grow="{-.8+.3*i:.1f}" data-dur="0.8"></i></div>' for i,v in enumerate(tx))
reel=f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><link rel="stylesheet" href="marca/reel.css"><style>{rc}</style></head><body>
<section class="cena night" data-dur="3.4" data-camera="aproxima"><div class="quadrado livre" style="width:460px;height:460px;left:-220px;top:1280px;background:rgba(0,206,201,.10)" data-flutua></div><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-escuro.svg" data-in="-1">
<div class="t1" style="font-size:100px;line-height:1.06;margin-top:90px" data-palavras data-in="-0.9" data-ritmo="0.07">Antecipei o cartão. Quanto me custou?</div>
<p class="ap" style="font-size:38px;margin-top:22px;color:#F5F6FA;white-space:nowrap" data-in="-0.7">Exemplo: R$ 12.000 em 6x, taxa de 2% ao mês.</p>
<div class="esc">{col}</div><div class="eix"><span>1ª</span><span>2ª</span><span>3ª</span><span>4ª</span><span>5ª</span><span>6ª</span></div>
<div class="tot"><b data-count="840" data-prefix="R$ " data-in="-0.5" data-dur="2.6" data-from="left">R$ 0</b><span data-in="-0.4">de taxa<br>no total</span></div></div></section>
<section class="cena blue" data-dur="3.3" data-trans="empurra" data-camera="desliza"><div class="bigm livre" style="right:-60px;top:1200px" data-in="0" data-flutua>7%</div><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-sobre-azul.svg" data-in="0">
<div class="t2" style="font-size:104px" data-palavras data-in="0" data-ritmo="0.06">2% ao mês viraram 7% da venda.</div>
<div class="ct"><div class="f" data-in="0.4" data-from="left">3,5 meses × 2% = 7%<small>prazo médio das 6 parcelas × taxa do mês</small></div><div class="f r" data-in="1.3" data-from="left" data-pulsa="1.9" data-som="impacto">12.000 − 840 = 11.160<small style="color:#fff">o que cai na conta (valores de exemplo)</small></div></div></div></section>
<section class="cena cloud" data-dur="3.1" data-trans="mascara" data-camera="afasta"><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-claro.svg" data-in="0"><div class="rot" data-in="0" style="margin-top:40px"><span class="marcador acc-bg"></span>Na prática, antes do sim</div>
<div class="passos"><div class="p" data-in="0.1" data-from="left"><span class="n">1</span><span>Vejo quanto falta no caixa</span></div><div class="p" data-in="0.7" data-from="left"><span class="n">2</span><span>Antecipo só as primeiras parcelas</span></div><div class="p" data-in="1.3" data-from="left"><span class="n" data-pulsa="2.1">3</span><span>As 2 primeiras: R$ 120 de taxa, não R$ 840</span></div></div></div></section>
{cta(True,'TAXA','que eu te mando a planilha da antecipação.',1.9,230)}
</body></html>'''
(D/'p3/reel.html').write_text(reel)
