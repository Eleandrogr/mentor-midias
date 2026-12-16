import datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.worksheet.datavalidation import DataValidation
H=PatternFill('solid',fgColor='0984E3');W=Font(bold=True,color='FFFFFF');IN=Font(color='0984E3');BD=Font(bold=True)
def cab(ws,r,hs):
    for i,h in enumerate(hs,1):
        c=ws.cell(r,i,h);c.fill=H;c.font=W;c.alignment=Alignment(wrap_text=True,vertical='center')
    ws.row_dimensions[r].height=48
M='R$ #,##0.00'
# ---- venda de férias
wb=Workbook();ws=wb.active;ws.title='Venda de férias'
ws['A1']='Mentor · Planilha da venda de férias (abono) — Clareza para decidir.';ws['A1'].font=Font(bold=True,size=13)
ws['A2']='Preencha as colunas em azul. Valores de exemplo, antes de descontos e encargos.'
cab(ws,4,['Funcionário','Início do ano de trabalho (período aquisitivo)','O ano fecha em','Pode pedir até (15 dias antes)','Data do pedido','Pedido no prazo?','Salário (R$)','Dias de férias a que tem direito','Dias que quer vender','Dentro do limite de 1/3?','Férias dos dias de descanso (R$)','Abono dos dias vendidos (R$)','1/3 de férias (R$)','Dias trabalhados no mês (R$)','Total se vender (R$)','Total se descansar tudo (R$)','Diferença no caixa (R$)'])
ex=[('Exemplo 1',dt.date(2026,2,10),dt.date(2026,12,17),3000,30,10),('Exemplo 2',dt.date(2026,1,5),dt.date(2026,12,28),2400,30,10)]
for r in range(5,25):
    if r-5<len(ex):
        n,a,p,s,d,v=ex[r-5]
        for col,x in zip('ABEGHI',(n,a,p,s,d,v)): ws[f'{col}{r}']=x
    f={'C':f'=IF(B{r}="","",EDATE(B{r},12)-1)','D':f'=IF(B{r}="","",C{r}-15)','F':f'=IF(OR(B{r}="",E{r}=""),"",IF(E{r}<=D{r},"Sim","Não: depende de acordo"))','J':f'=IF(OR(H{r}="",I{r}=""),"",IF(I{r}<=H{r}/3,"Sim","Não: passa de 1/3"))',
    'K':f'=IF(G{r}="","",G{r}/30*(H{r}-I{r}))','L':f'=IF(G{r}="","",G{r}/30*I{r})','M':f'=IF(G{r}="","",G{r}/30*H{r}/3)','N':f'=IF(G{r}="","",G{r}/30*I{r})','O':f'=IF(G{r}="","",SUM(K{r}:N{r}))','P':f'=IF(G{r}="","",G{r}/30*H{r}*4/3)','Q':f'=IF(G{r}="","",O{r}-P{r})'}
    for c,x in f.items(): ws[f'{c}{r}']=x
    for c in 'ABEGHI': ws[f'{c}{r}'].font=IN
    for c in 'BCDE': ws[f'{c}{r}'].number_format='dd/mm/yyyy'
    for c in 'GKLMNOPQ': ws[f'{c}{r}'].number_format=M
    ws[f'Q{r}'].font=BD
for i,t in enumerate(['Regras usadas: CLT, art. 143 (até 1/3 das férias; pedido até 15 dias antes do término do período aquisitivo) e art. 145 (pagamento até 2 dias antes do início das férias).','Nas férias coletivas, a venda depende de acordo coletivo (art. 143, § 2º). Confira também a convenção da categoria.','O 1/3 foi calculado uma vez, sobre os 30 dias. Confirme o cálculo, os descontos e os encargos com o seu contador.','Fonte: https://www.planalto.gov.br/ccivil_03/decreto-lei/del5452compilado.htm']): ws[f'A{27+i}']=t
ws.freeze_panes='B5'
for c,w in zip('ABCDEFGHIJKLMNOPQ',[24,18,14,16,14,22,14,13,12,19,17,16,14,16,16,18,16]): ws.column_dimensions[c].width=w
wb.save('materiais/planilha-venda-de-ferias.xlsx')
# ---- antecipação
wb=Workbook();ws=wb.active;ws.title='Antecipação'
ws['A1']='Mentor · Planilha da antecipação do cartão — Clareza para decidir.';ws['A1'].font=Font(bold=True,size=13)
ws['A2']='Preencha as células em azul. Valores de exemplo. Conta simples: valor × taxa do mês × meses adiantados.'
for r,(a,b,f) in enumerate([('Taxa de antecipação ao mês',0.02,'0.00%'),('Quanto falta no caixa (R$)',3800,M)],4):
    ws[f'A{r}']=a;ws[f'B{r}']=b;ws[f'B{r}'].font=IN;ws[f'B{r}'].number_format=f
cab(ws,7,['Parcela','Cai daqui a quantos meses','Valor a receber (R$)','Antecipar? (Sim/Não)','Taxa se antecipar (R$)','Recebo agora (R$)','Taxa cobrada nesta escolha (R$)'])
for i in range(12):
    r=8+i
    ws[f'A{r}']=f'{i+1}ª';ws[f'B{r}']=i+1;ws[f'C{r}']=2000 if i<6 else 0;ws[f'D{r}']='Sim' if i<2 else 'Não'
    ws[f'E{r}']=f'=C{r}*$B$4*B{r}';ws[f'F{r}']=f'=IF(D{r}="Sim",C{r}-E{r},0)';ws[f'G{r}']=f'=IF(D{r}="Sim",E{r},0)'
    for c in 'BCD': ws[f'{c}{r}'].font=IN
    for c in 'CEFG': ws[f'{c}{r}'].number_format=M
dv=DataValidation(type='list',formula1='"Sim,Não"');ws.add_data_validation(dv);dv.add('D8:D19')
res=[('Total a receber (R$)','=SUM(C8:C19)',M),('Taxa se antecipar tudo (R$)','=SUM(E8:E19)',M),('Taxa de tudo, em % da venda','=IFERROR(B23/B22,0)','0.0%'),('Taxa da minha escolha (R$)','=SUM(G8:G19)',M),('Recebo agora com a minha escolha (R$)','=SUM(F8:F19)',M),('Cobre o que falta no caixa?','=IF(B26>=B5,"Sim","Não: antecipe mais uma parcela")','General'),('Economia contra antecipar tudo (R$)','=B23-B25',M)]
for i,(a,b,f) in enumerate(res): ws[f'A{22+i}']=a;ws[f'B{22+i}']=b;ws[f'B{22+i}'].number_format=f;ws[f'B{22+i}'].font=BD
ws['A30']='Cada maquininha ou banco calcula de um jeito (por dias, juros compostos, tarifa fixa). Compare com o valor líquido que aparece na tela antes de confirmar.'
for c,w in zip('ABCDEFG',[40,22,18,16,18,18,20]): ws.column_dimensions[c].width=w
wb.save('materiais/planilha-antecipacao-cartao.xlsx')
# ---- cartaz e mensagens
msg=[('WhatsApp: lista de clientes','Oi, [nome]. Nosso horário de fim de ano: 24/12 das [9h às 17h], 25/12 fechado, 26/12 das [9h às 18h], 31/12 das [9h às 16h] e 01/01 fechado. Precisa separar alguma peça? Responda aqui.'),
('WhatsApp: mensagem de ausência','Estamos fechados hoje. Voltamos em [26/12], às [9h]. Deixe seu pedido aqui que eu respondo na volta.'),
('Instagram: story e destaque','Dia 24 a loja fecha às [17h]. Salve os horários de fim de ano: 24/12 [9h às 17h], 25/12 fechado, 26/12 [9h às 18h], 31/12 [9h às 16h].'),
('Google: descrição do horário especial','Horário especial de fim de ano. Pedidos pelo WhatsApp [número].')]
css='''@page{size:A4;margin:0}body{margin:0;background:#fff;color:#1E272E;font-family:"Geist"}.pg{width:210mm;height:296mm;box-sizing:border-box;padding:16mm 18mm;page-break-after:always;display:flex;flex-direction:column}.pg:last-child{page-break-after:auto}
h1{font:800 46pt "Saira";text-transform:uppercase;line-height:.95;margin:14mm 0 8mm}.l{display:grid;grid-template-columns:1fr 1.1fr;border-bottom:2px solid #C5CBD3;padding:6.5mm 0;font-size:24pt;font-weight:600;align-items:baseline}.l b{font:600 24pt "Geist Mono";color:#0984E3;text-align:right}
h2{font:800 24pt "Saira";text-transform:uppercase;margin:8mm 0 2mm}.s{font-size:11.5pt;color:#5B6670;margin:0 0 4mm}.m{border:1.5px solid #C5CBD3;border-radius:4mm;padding:4mm 5mm;margin-bottom:4mm}.m b{font-size:12pt;color:#0984E3}.m p{font-size:12pt;line-height:1.45;margin:2mm 0 0}.c{font-size:12pt;line-height:1.7;margin:0}.f{margin-top:auto;font-size:9.5pt;color:#5B6670}'''
lin=lambda a:f'<div class="l"><span>{a}</span><b>____h às ____h</b></div>'
html=f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><link rel="stylesheet" href="marca/base.css"><style>{css}</style></head><body>
<div class="pg"><img src="marca/logos/mentor-logo-claro.svg" style="height:12mm;align-self:flex-start"><h2>Antes de avisar, confira</h2><p class="s">Troque o que está entre colchetes. Os horários são exemplo.</p><p class="c">☐ Horário fechado com a equipe e com o shopping ou condomínio, se houver<br>☐ Horário especial no Google (Perfil da Empresa)<br>☐ Instagram: bio, story e destaque<br>☐ WhatsApp: lista de clientes e mensagem de ausência<br>☐ Cartaz na porta (próxima página)</p><h2>Mensagens prontas</h2>{"".join(f'<div class="m"><b>{a}</b><p>{b}</p></div>' for a,b in msg)}<div class="f">Veja na convenção da sua categoria se há regra para o horário de 24 e 31/12. Mentor — Clareza para decidir.</div></div>
<div class="pg"><h1>Nosso horário de fim de ano</h1>{lin("24/12 · quinta")}{lin("25/12 · sexta").replace("____h às ____h","fechado")}{lin("26/12 · sábado")}{lin("27/12 · domingo")}{lin("31/12 · quinta")}{lin("01/01 · sexta").replace("____h às ____h","fechado")}<p style="font-size:20pt;font-weight:600;margin-top:12mm">Pedidos pelo WhatsApp: ______________________</p></div></body></html>'''
open('materiais/modelo-aviso-horario-fim-de-ano.html','w').write(html)
from playwright.sync_api import sync_playwright
from pathlib import Path
t=Path('.m-tmp.html');t.write_text(html)
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.goto('file://'+str(t.resolve()));g.pdf(path='materiais/modelo-aviso-horario-fim-de-ano.pdf',prefer_css_page_size=True,print_background=True);b.close()
t.unlink()
