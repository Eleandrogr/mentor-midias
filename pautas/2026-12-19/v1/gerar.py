import json,re
from pathlib import Path
D=Path('pautas/2026-12-19/v1'); V='pautas/2026-12-18/v1'
est=lambda f: re.search(r'<style>(.*?)</style>',open(V+f).read(),re.S).group(1)
pg=lambda css,b: f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><link rel="stylesheet" href="marca/reel.css"><style>{css}</style></head><body>{b}</body></html>'
# ---------- p1 story
css=est('/p1/story.html')+'''
 .m{grid-template-columns:1fr 90px 250px} .resp .s{margin-top:16px}
 .seta{position:absolute;right:-150px;top:560px;width:420px;height:420px;border:40px solid rgba(30,39,46,.12);border-radius:50%;border-left-color:transparent}
'''
ms=[('Perfeita','6','prateleira',0),('Caixa aberta','2','oferta',0),('Com defeito','1','fornecedor',0)]
assert sum(int(m[1]) for m in ms)==9
li=''.join(f'<div class="m"><span>{a}</span><b>{v}</b><span>{q}</span></div>' for a,v,q,d in ms)
P=lambda L: ''.join(f'<div class="p"><span class="n">{i}</span><span>{t}</span></div>' for i,t in enumerate(L,1))
(D/'p1/story.html').write_text(pg(css,f'''
<section class="cena blue"><div class="seta livre"></div><div class="camera">
<img class="logo" src="marca/logos/mentor-logo-sobre-azul.svg" style="height:64px;align-self:flex-start">
<div><div class="q">Dia 26 tem troca. Cadê a peça que voltou?</div></div>
<div><div class="ex"><div class="tt"><span>Voltaram na troca</span><small>exemplo</small></div>{li}
<div class="tt2"><span>Sem lançar, somem</span><b>9 peças</b></div></div>
<div class="ps" style="margin-top:24px">{P(["Separo um canto só para as trocas","Olho a peça na frente do cliente","Lanço no estoque para onde ela foi"])}</div></div>
<div class="resp"><div class="p1">Responda este story com</div><div class="k">DEVOLUÇÃO</div><div class="s">e eu te mando a planilha das peças que voltam.</div><div class="c">Hoje, 12h15, no feed: meu funcionário faltou no sábado.</div></div>
</div></section>'''))
# ---------- p2
base=est('/p2/s2.html')+'''
.lv{margin-top:38px;display:flex;flex-direction:column;gap:20px}
.lv .b{border-radius:24px;padding:26px 32px;background:rgba(245,246,250,.08);border:2px solid rgba(245,246,250,.22);display:flex;justify-content:space-between;align-items:center;gap:20px;font-size:46px;font-weight:600}
.lv .b b{font:600 42px "Geist Mono",monospace;color:var(--cyan);white-space:nowrap}
.dia{display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:38px}
.dia .b{background:#F5F6FA;color:var(--night);border-radius:26px;padding:26px 30px;font-size:40px;font-weight:600;line-height:1.2}
.dia .b b{display:block;font:800 110px "Saira";line-height:1;margin-top:10px;white-space:nowrap}
@media (min-height:1500px){.dia{gap:18px}.dia .b{padding:24px 22px}.dia .b b{font-size:92px}}
.tl{display:flex;justify-content:space-between;align-items:baseline;margin-top:26px;font-size:48px;font-weight:600}.tl b{font:800 130px "Saira";line-height:.9;color:var(--night);white-space:nowrap}
'''
doc=lambda b: pg(base,b)
def logo(v,i): return f'<img class="logo" src="marca/logos/mentor-logo-{v}.svg" data-in="{i}" style="align-self:flex-start">'
F2='Fonte: Lei 605/1949, art. 6º, § 1º; CLT, art. 473.'
F3='Exemplo: salário de R$ 3.000 ÷ 30.<br>Fonte: Lei 605/1949, art. 6º; CLT, art. 130.'
def s2(first,dur,tr):
    o=-0.6 if first else 0.2
    L=[("Doença","com atestado"),("Casamento","até 3 dias"),("Morte na família","até 2 dias")]
    li=''.join(f'<div class="b" data-in="{o+.2+.7*i:.1f}" data-from="left"><span>{a}</span><b>{b}</b></div>' for i,(a,b) in enumerate(L))
    return f'''<section class="cena night" data-dur="{dur}" {tr} data-camera="desliza"><div class="big livre" style="right:-30px" data-flutua>R$ 0</div><div class="camera" style="justify-content:space-between">{logo("escuro",-1 if first else 0)}
<div><div class="t2" style="font-size:108px" data-palavras data-in="{-0.8 if first else 0}" data-ritmo="0.07">Tem motivo na lei? Não desconto.</div>
<div class="lv">{li}</div>
<div class="rg" data-in="{o+2.8:.1f}" data-from="left" data-pulsa="{o+3.6:.1f}" data-som="impacto">A lista é maior. Confiro antes de descontar.</div></div>
<p class="fn" style="margin:0;opacity:1;color:#A3AFB8" data-in="{-.3 if first else .4}">{F2}</p></div></section>'''
def s3(first,dur,tr):
    o=-0.5 if first else 0.3
    return f'''<section class="cena blue" data-dur="{dur}" {tr} data-camera="afasta"><div class="quad livre" data-flutua></div><div class="camera" style="justify-content:space-between">{logo("sobre-azul",-1 if first else 0)}
<div><div class="t2" style="font-size:104px" data-palavras data-in="{-0.8 if first else 0}" data-ritmo="0.07">Sem motivo? Perde o dia e o repouso.</div>
<div class="dia"><div class="b" data-in="{o+.2:.1f}" data-from="left">O sábado<b>R$ 100</b></div><div class="b" data-in="{o+1.0:.1f}" data-from="right">O repouso<b>R$ 100</b></div></div>
<div class="tl" data-in="{o+1.8:.1f}" data-from="left"><span>Desconto</span><b data-pulsa="{o+2.3:.1f}" data-som="impacto">R$ 200</b></div>
<div class="cmp" data-in="{o+2.9:.1f}" data-from="left" data-pulsa="{o+3.6:.1f}">Com 6 faltas assim no ano, as férias caem de 30 para 24 dias.</div></div>
<p class="fn" style="margin:0;color:rgba(255,255,255,.95);opacity:1" data-in="{-.3 if first else .4}">{F3}</p></div></section>'''
passos=[("Pergunto o motivo no mesmo dia","Por mensagem, para ficar escrito."),("Peço o comprovante","Atestado, certidão ou declaração."),("Confiro a lei e o sindicato","O acordo coletivo pode dar mais dias."),("Anoto no ponto","Com motivo ou sem motivo."),("Mando ao contador","Antes de fechar a folha do mês.")]
def s4(anim,dur=0,tr=''):
    it=''.join(f'<div class="it" {f"""data-in="{.6+.5*i:.2f}" data-from="left" """ if anim else ""}><span class="n">{i+1}</span><span>{a}<small>{b}</small></span></div>' for i,(a,b) in enumerate(passos))
    return f'''<section class="cena cloud" data-dur="{dur}" {tr} data-camera="desliza"><div class="camera" style="justify-content:space-between"><img class="logo" src="marca/logos/mentor-logo-claro.svg" style="align-self:flex-start"><div><div class="rot"><span class="marcador acc-bg"></span>Na prática, esta semana</div><div class="t2" style="font-size:92px;margin-top:22px" {'data-palavras data-in="0" data-ritmo="0.06"' if anim else ''}>Antes de descontar</div><div class="ck">{it}</div></div><p class="fn" style="margin:0;color:var(--muted-light);opacity:1">Fonte: Lei 605/1949, art. 6º; CLT, arts. 130 e 473.</p></div></section>'''
def cta(anim,pal,txt,dur=0,tam=170):
    a=lambda s: s if anim else ''
    return f'''<section class="cena blue" data-dur="{dur}" data-trans="zoom" data-camera="aproxima"><div class="quad livre" style="top:auto;bottom:-120px" {a('data-flutua')}></div><div class="camera"><img src="marca/logos/mentor-logo-sobre-azul.svg" style="height:96px;align-self:flex-start" {a('data-in="0"')}><div class="fala" style="font-size:96px;margin-top:56px" {a('data-palavras data-in="0.05"')}>Comente</div><div class="cta" style="font-size:{tam}px" {a('data-in="0.2" data-from="zoom" data-pulsa="0.9" data-som="impacto"')}>{pal}</div><div class="fala" style="font-size:64px;margin-top:24px" {a('data-palavras data-in="0.35" data-ritmo="0.05"')}>{txt}</div></div></section>'''
T='que eu te mando a planilha de faltas da equipe.'
(D/'p2/s2.html').write_text(doc(s2(True,5.5,'')));(D/'p2/s3.html').write_text(doc(s3(True,5.5,'')))
(D/'p2/s4.html').write_text(doc(s4(False)));(D/'p2/s5.html').write_text(doc(cta(False,'ATESTADO',T,0,165)))
bar=lambda r,v,w,c,i,cor: f'''<div style="display:flex;justify-content:space-between;font-size:40px;{cor}"><span>{r}</span><b style="font-family:'Geist Mono'">{v}</b></div><div style="height:60px;border-radius:14px;position:relative;overflow:hidden;background:rgba(30,39,46,.08)"><i style="position:absolute;inset:0 auto 0 0;width:{w}%;border-radius:14px;background:{c}" data-growx="{i}" data-dur="1.0"></i></div>'''
c1=f'''<section class="cena cloud" data-dur="3.0" data-camera="aproxima"><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-claro.svg" data-in="-1"><div class="t1" style="font-size:104px;margin-top:60px" data-palavras data-in="-0.9" data-ritmo="0.08">Meu funcionário faltou no sábado. Desconto?</div><div style="margin-top:44px;display:flex;flex-direction:column;gap:18px" data-in="-0.5">
{bar("Até 5 faltas no ano","30 dias",100,"#C5CBD3",-0.3,"")}{bar("De 6 a 14 faltas","24 dias",80,"var(--blue)",0.5,"color:var(--blue);font-weight:600")}<div style="font-size:34px;color:var(--muted-light);line-height:1.3">Dias de férias, pelas faltas sem motivo.<br>Fonte: CLT, art. 130.</div></div></div></section>'''
(D/'p2/video.html').write_text(doc(c1+s2(False,5.2,'data-trans="empurra"')+s3(False,5.5,'data-trans="mascara"')+s4(True,4.3,'data-trans="sobe"')+cta(True,'ATESTADO',T,2.6,155)))
json.dump({"fundo":"cloud","titulo":"Meu funcionário faltou no sábado. Desconto?","apoio":"Dias de férias, pelas faltas sem motivo no ano. Fonte: CLT, art. 130.","previa":{"tipo":"barras","series":[{"rotulo":"Até 5 faltas","valor":30},{"rotulo":"De 6 a 14","valor":24,"destaque":True}],"sufixo":""},"chamada":"Arraste para ver quando a lei deixa"},open(D/'p2/capa.json','w'),ensure_ascii=False,indent=1)
# ---------- p3 reel
rc=est('/p3/reel.html')+'''
.fl{display:grid;grid-template-columns:190px 1fr;gap:26px;margin-top:40px;align-items:stretch}
.cxa{background:rgba(245,246,250,.08);border:3px solid #A3AFB8;border-radius:22px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px;font:600 34px "Geist"}
.cxa u{display:block;width:104px;height:74px;border-radius:12px;border:6px solid #F5F6FA;position:relative}.cxa u:after{content:"";position:absolute;left:50%;bottom:-30px;width:72px;height:12px;margin-left:-36px;border-radius:6px;background:#F5F6FA}
.gt{display:grid;grid-template-columns:repeat(5,1fr);gap:22px 14px}
.pes{display:flex;flex-direction:column;align-items:center;gap:8px}.pes i{width:54px;height:54px;border-radius:50%;background:#7C8994}.pes s{width:84px;height:92px;border-radius:42px 42px 12px 12px;background:#7C8994}
.pes.k i,.pes.k s{background:var(--cyan)}
.at{margin-top:44px;display:flex;flex-direction:column;gap:34px}
.at .h{display:flex;justify-content:space-between;align-items:baseline;font-size:44px;font-weight:600}.at .h b{font:600 44px "Geist Mono",monospace;white-space:nowrap}
.at .t{height:84px;border-radius:16px;margin-top:12px;position:relative;background:rgba(255,255,255,.16);overflow:hidden}.at .t i{position:absolute;inset:0 auto 0 0;border-radius:16px;background:rgba(255,255,255,.6)}
.at .k{color:var(--night)}.at .k .t i{background:var(--night)}
'''
cheg,m1,m2=30,3,2
assert 60/m1==20 and 60/m2==30 and cheg-60/m1==10
pes=''.join(f'<div class="pes {"k" if i==9 else ""}" data-in="{-.7+.27*i if i else -.8:.2f}" data-from="right" {"data-pulsa=2.4 data-som=impacto" if i==9 else ""}><i></i><s></s></div>' for i in range(10))
(D/'p3/reel.html').write_text(pg(rc,f'''
<section class="cena night" data-dur="3.4" data-camera="aproxima"><div class="quadrado livre" style="width:460px;height:460px;left:-220px;top:1280px;background:rgba(0,206,201,.10)" data-flutua></div><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-escuro.svg" data-in="-1">
<div class="t1" style="font-size:116px;line-height:1.04;margin-top:80px" data-palavras data-in="-0.9" data-ritmo="0.07">Fila no caixa. Quem desiste?</div>
<p class="ap" style="font-size:40px;margin-top:22px;color:#F5F6FA" data-in="-0.7">Exemplo: chegam 30 por hora. Atendo 20.</p>
<div class="fl"><div class="cxa" data-in="-1"><u></u><span style="margin-top:26px">Caixa</span></div><div class="gt">{pes}</div></div>
<div class="tot" style="margin-top:40px"><b style="width:auto" data-count="10" data-in="-0.5" data-dur="2.6" data-from="left">0</b><span data-in="-0.4">pessoas na fila<br>depois de 1 hora</span></div></div></section>
<section class="cena blue" data-dur="3.6" data-trans="empurra" data-camera="desliza"><div class="bigm livre" style="right:-40px;top:1230px" data-in="0" data-flutua>−1 min</div><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-sobre-azul.svg" data-in="0">
<div class="t2" style="font-size:104px;margin-top:70px" data-palavras data-in="0" data-ritmo="0.06">O embrulho trava o caixa.</div>
<p class="ap" style="font-size:40px;margin-top:20px" data-in="0.2">Exemplo: clientes atendidos por hora.</p>
<div class="at"><div data-in="0.4" data-from="left"><div class="h"><span>Cobra e embrulha: 3 min</span><b>20</b></div><div class="t"><i style="width:66.7%" data-growx="0.6" data-dur="0.9"></i></div></div>
<div class="k" data-in="1.2" data-from="left"><div class="h"><span>Só cobra: 2 min</span><b>30</b></div><div class="t"><i style="width:100%" data-growx="1.4" data-dur="0.9"></i></div></div></div>
<div class="fala" style="font-size:50px;margin-top:36px;max-width:760px;color:var(--night)" data-in="2.1" data-from="left" data-pulsa="2.7" data-som="impacto">Chegam 30, atendo 30. A fila não cresce.</div></div></section>
<section class="cena cloud" data-dur="3.1" data-trans="mascara" data-camera="afasta"><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-claro.svg" data-in="0"><div class="rot" data-in="0" style="margin-top:40px"><span class="marcador acc-bg"></span>Na prática, até o dia 24</div>
<div class="passos"><div class="p" data-in="0.1" data-from="left"><span class="n">1</span><span>Cronometro 5 atendimentos</span></div><div class="p" data-in="0.7" data-from="left"><span class="n">2</span><span>Um cobra, outro embrulha</span></div><div class="p" data-in="1.3" data-from="left"><span class="n" data-pulsa="2.1">3</span><span>Deixo troco e sacola prontos antes do pico</span></div></div></div></section>
{cta(True,'FILA','que eu te mando a planilha da fila do caixa.',2.0,260)}'''))
