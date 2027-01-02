import datetime as dt
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.worksheet.datavalidation import DataValidation
from playwright.sync_api import sync_playwright
H=PatternFill('solid',fgColor='0984E3');W=Font(bold=True,color='FFFFFF');IN=Font(color='0984E3');BD=Font(bold=True)
def cab(ws,r,hs,larg):
    for i,(h,w) in enumerate(zip(hs,larg),1):
        c=ws.cell(r,i,h);c.fill=H;c.font=W;c.alignment=Alignment(wrap_text=True,vertical='center');ws.column_dimensions[c.column_letter].width=w
    ws.row_dimensions[r].height=48;ws.freeze_panes=ws.cell(r+1,1)
src=open('pautas/2026-12-31/v1/materiais.py').read()
CSS=src.split("CSS='''")[1].split("'''")[0]
doc=lambda b: f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><link rel="stylesheet" href="marca/base.css"><style>{CSS}</style></head><body><div class="p"><img src="marca/logos/mentor-logo-claro.svg" style="height:12mm">{b}</div></body></html>'
ck=lambda L: ''.join(f'<div class="it"><div class="box"></div><div>{a}<small>{b}</small></div></div>' for a,b in L)
# 1 checklist da apólice do seguro (story SEGURO)
m1=doc('''<h1>Checklist da apólice do seguro da loja</h1>
<p class="sub">Para ler a apólice em 5 minutos e levar as dúvidas ao corretor. Anote ao lado de cada item o que achou.</p>
<h2>1. Vigência</h2>'''+ck([("Data de início e de fim da vigência","Anote o fim na agenda com 30 dias de antecedência."),("A renovação é automática?","Se for, qual o aviso para não renovar ou mudar.")])+'''
<h2>2. Valor segurado</h2>'''+ck([("Valor do estoque na apólice","Compare com o estoque de hoje, pelo custo."),("Valor dos equipamentos e das instalações","Inclua o que comprou no ano: balcão, freezer, computador."),("Endereço certo","Depósito ou loja nova precisam estar na apólice.")])+'''
<h2>3. O que cobre e o que não cobre</h2>'''+ck([("Coberturas contratadas","Incêndio, roubo, danos elétricos, vendaval, quebra de vidros."),("Franquia de cada cobertura","Quanto sai do meu bolso em cada sinistro."),("Exclusões","O que está escrito como não coberto.")])+'''
<h2>4. Para ligar para o corretor</h2>
<div class="msg">Oi, [nome]. Revisei a apólice da loja. Quero conferir: [valor do estoque], [equipamento novo], [cobertura que faltou]. Podemos falar esta semana?</div>
<p class="ft">Mentor · Clareza para decidir. Checklist geral: a apólice e o corretor de vocês valem mais que este modelo. Sem dado de fonte externa.</p>''')
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page()
    for nome,h in (('checklist-apolice-do-seguro',m1),):
        Path(f'materiais/{nome}.html').write_text(h)
        tmp=Path(f'_{nome}.html');tmp.write_text(h)
        pg.goto('file://'+str(tmp.resolve()));pg.wait_for_timeout(400)
        pg.pdf(path=f'materiais/{nome}.pdf',format='A4',print_background=True);tmp.unlink()
    b.close()
# 2 planilha do estoque até a volta do fornecedor (carrossel FORNECEDOR)
wb=Workbook();ws=wb.active;ws.title='Estoque até a volta'
ws['A1']='Mentor · Estoque até a volta do fornecedor — Clareza para decidir.';ws['A1'].font=Font(bold=True,size=13)
ws['A2']='Uma linha por produto. Preencha em azul. A planilha calcula quantos dias o estoque aguenta, quanto preciso até a próxima entrega e quanto pedir antes de o fornecedor fechar.'
ws['A3']='Data de hoje';ws['A3'].font=BD;ws['B3']='=TODAY()';ws['B3'].number_format='DD/MM/YYYY'
cab(ws,5,['Produto','Fornecedor','Venda média por dia','Estoque hoje','Fornecedor volta em','Prazo de entrega depois da volta (dias)','Dias até a próxima entrega','Preciso até a entrega','Pedir antes de fechar','Estoque aguenta (dias)','Acaba em','Situação'],[26,20,12,12,14,16,14,14,14,14,14,34])
ex=[('Produto A (exemplo)','Fornecedor 1',4,40,dt.date(2027,1,20),3),('Produto B (exemplo)','Fornecedor 1',2,60,dt.date(2027,1,20),3),('Produto C (exemplo)','Fornecedor 2',10,80,dt.date(2027,1,13),5)]
for i in range(40):
    r=6+i
    if i<len(ex):
        for c,v in zip((1,2,3,4,5,6),ex[i]): ws.cell(r,c,v)
    for c in (1,2,3,4,5,6): ws.cell(r,c).font=IN
    ws.cell(r,5).number_format='DD/MM/YYYY';ws.cell(r,11).number_format='DD/MM/YYYY'
    ws.cell(r,7,f'=IF(E{r}="","",MAX(0,E{r}-$B$3)+F{r})')
    ws.cell(r,8,f'=IF(OR(C{r}="",G{r}=""),"",C{r}*G{r})')
    ws.cell(r,9,f'=IF(H{r}="","",MAX(0,H{r}-D{r}))')
    ws.cell(r,10,f'=IF(OR(C{r}="",C{r}=0,D{r}=""),"",ROUNDDOWN(D{r}/C{r},0))')
    ws.cell(r,11,f'=IF(J{r}="","",$B$3+J{r})')
    ws.cell(r,12,f'=IF(I{r}="","",IF(I{r}=0,"ok: o estoque chega até a entrega","pedir "&I{r}&" antes de o fornecedor fechar"))')
R=[('Produtos na lista','=COUNTA(A6:A45)'),('Produtos que precisam de pedido','=COUNTIF(L6:L45,"pedir*")'),('Total de peças a pedir','=SUM(I6:I45)')]
for r,(a,f) in enumerate(R,48): ws[f'A{r}']=a;ws[f'I{r}']=f;ws[f'A{r}'].font=BD
ws['A52']='A conta: venda média por dia × dias até a próxima entrega − estoque de hoje = quanto pedir antes de o fornecedor fechar. Dias até a entrega = dias até ele voltar + prazo de entrega.'
ws['A53']='Linhas 6 a 8 são exemplo: troque pelos seus produtos. Para a venda média por dia, use as vendas de janeiro do ano passado ÷ 31, ou as últimas 4 semanas ÷ 28.'
wb.save('materiais/planilha-estoque-ate-a-volta-do-fornecedor.xlsx')
# 3 planilha dos prazos de experiência (reel PRAZO)
CLT='https://www.planalto.gov.br/ccivil_03/decreto-lei/del5452compilado.htm'
wb=Workbook();ws=wb.active;ws.title='Prazos de experiência'
ws['A1']='Mentor · Prazos do contrato de experiência — Clareza para decidir.';ws['A1'].font=Font(bold=True,size=13)
ws['A2']='Uma linha por pessoa contratada em experiência. Preencha em azul. A planilha calcula quando vence o 1º prazo, o limite de 90 dias e quantos dias faltam.'
ws['A3']='Data de hoje';ws['A3'].font=BD;ws['B3']='=TODAY()';ws['B3'].number_format='DD/MM/YYYY'
cab(ws,5,['Nome','Função','Início','1º prazo (dias)','Vence o 1º prazo','Prorrogou? (sim/não)','Prorrogação (dias)','Vence a prorrogação','Limite de 90 dias','Total de dias','Faltam (dias)','Situação','Decisão (fica/sai) e data'],[22,18,12,12,14,14,14,14,14,10,10,40,24])
dv=DataValidation(type='list',formula1='"sim,não"',allow_blank=True);ws.add_data_validation(dv)
ex=[('Pessoa 1 (exemplo)','Vendedora',dt.date(2026,12,1),45,'não',None),('Pessoa 2 (exemplo)','Caixa',dt.date(2026,12,1),30,'sim',60),('Pessoa 3 (exemplo)','Estoquista',dt.date(2026,12,10),45,'sim',50)]
for i in range(30):
    r=6+i
    if i<len(ex):
        for c,v in zip((1,2,3,4,6,7),ex[i]):
            if v is not None: ws.cell(r,c,v)
    for c in (1,2,3,4,6,7,13): ws.cell(r,c).font=IN
    dv.add(ws.cell(r,6))
    for c in (3,5,8,9): ws.cell(r,c).number_format='DD/MM/YYYY'
    ws.cell(r,5,f'=IF(OR(C{r}="",D{r}=""),"",C{r}+D{r}-1)')
    ws.cell(r,8,f'=IF(OR(E{r}="",F{r}<>"sim",G{r}=""),"",E{r}+G{r})')
    ws.cell(r,9,f'=IF(C{r}="","",C{r}+89)')
    ws.cell(r,10,f'=IF(D{r}="","",D{r}+IF(F{r}="sim",N(G{r}),0))')
    ws.cell(r,11,f'=IF(E{r}="","",IF(H{r}<>"",H{r},E{r})-$B$3)')
    ws.cell(r,12,f'=IF(C{r}="","",IF(J{r}>90,"passa de 90 dias: revise com o contador",IF(K{r}<0,"prazo vencido: fale com o contador",IF(K{r}<=7,"decidir esta semana","no prazo"))))')
ws['A38']='Regra: o contrato de experiência não pode passar de 90 dias (CLT, art. 445, parágrafo único). Prorrogado mais de uma vez, passa a valer sem prazo (CLT, art. 451). Exemplo: início em 1º/12/2026 com 45 dias → 1º prazo vence em 14/01/2027; +45 dias → limite em 28/02/2027.'
ws['A39']='Linhas 6 a 8 são exemplo. Prazos contados em dias corridos, incluindo o dia do início. Confirme com o contador antes de decidir.'
ws['A40']=f'Fonte: CLT (Decreto-Lei 5.452/1943), arts. 445 e 451 — {CLT}'
wb.save('materiais/planilha-prazos-de-experiencia.xlsx')
print('ok')
