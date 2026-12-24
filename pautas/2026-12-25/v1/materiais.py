import datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
H=PatternFill('solid',fgColor='0984E3');W=Font(bold=True,color='FFFFFF');IN=Font(color='0984E3');BD=Font(bold=True);M='R$ #,##0.00';DT='dd/mm/yyyy'
def cab(ws,tit,sub,hs,larg,r):
    ws['A1']=tit;ws['A1'].font=Font(bold=True,size=13);ws['A2']=sub
    for i,h in enumerate(hs,1):
        c=ws.cell(r,i,h);c.fill=H;c.font=W;c.alignment=Alignment(wrap_text=True,vertical='center');ws.column_dimensions[c.column_letter].width=larg[i-1]
    ws.row_dimensions[r].height=48;ws.freeze_panes=ws.cell(r+1,2)
# 1 escala do Ano-Novo (story ESCALA)
wb=Workbook();ws=wb.active;ws.title='Escala 01-01'
cab(ws,'Mentor · Planilha da escala do Ano-Novo (01/01/2027) — Clareza para decidir.','Uma linha por pessoa. Preencha em azul. Feriado trabalhado: pague em dobro ou dê outro dia de folga (Lei 605/1949, art. 9º). Linhas de exemplo: apague e use as suas.',['Nome','Salário do mês (R$)','Valor do dia (R$)','Trabalha em 01/01? (sim/não)','Compensação (folga/dobro)','Data da folga','A pagar a mais no feriado (R$)','Situação'],[22,16,14,16,18,14,18,50],4)
ex=[('Ana',2200,'sim','folga',dt.date(2027,1,5)),('Bruno',2200,'sim','dobro',None),('Carla',2200,'não',None,None)]
for r in range(5,65):
    if r-5<len(ex):
        for c,x in zip('ABDEF',ex[r-5]):
            if x is not None: ws[f'{c}{r}']=x
    ws[f'C{r}']=f'=IF(B{r}="","",ROUND(B{r}/30,2))'
    ws[f'G{r}']=f'=IF(AND(LOWER(D{r})="sim",LOWER(E{r})="dobro"),C{r},0)'
    ws[f'H{r}']=f'=IF(A{r}="","",IF(LOWER(D{r})<>"sim","Folga no feriado",IF(LOWER(E{r})="folga",IF(F{r}="","Marque a data da folga","Folga em "&TEXT(F{r},"dd/mm/yyyy")),IF(LOWER(E{r})="dobro","Pagar o dia em dobro na folha de janeiro","Combine: folga ou dobro"))))'
    for c in 'ABDEF': ws[f'{c}{r}'].font=IN
    for c in 'BCG': ws[f'{c}{r}'].number_format=M
    ws[f'F{r}'].number_format=DT
ws['A66']='Total a pagar a mais';ws['A66'].font=BD;ws['G66']='=SUM(G5:G65)';ws['G66'].number_format=M;ws['G66'].font=BD
ws['A67']='Trabalham no feriado';ws['G67']='=COUNTIF(D5:D65,"sim")'
w=wb.create_sheet('Como usar');w.column_dimensions['A'].width=110
for i,t in enumerate(['Feriado trabalhado: a remuneração é paga em dobro, salvo se o empregador determinar outro dia de folga (Lei 605/1949, art. 9º).','Valor do dia: salário do mês ÷ 30 (estimativa; confira com o contador como entra na folha).','Comércio: abrir em feriado depende do que diz a convenção coletiva do seu sindicato. Confira antes de montar a escala.','Na prática: confira a convenção, feche hoje quem trabalha no dia 1º e combine com cada pessoa a folga ou o pagamento em dobro.','Fonte: https://planalto.gov.br/ccivil_03/leis/l0605.htm','Material informativo. Confirme o seu caso com o contador.'],1): w[f'A{i}']=t
wb.save('materiais/planilha-escala-ano-novo.xlsx')
# 2 previsão de janeiro (carrossel JANEIRO)
wb=Workbook();ws=wb.active;ws.title='Previsao'
ws['A1']='Mentor · Planilha da previsão de janeiro — Clareza para decidir.';ws['A1'].font=Font(bold=True,size=13)
ws['A2']='Preencha em azul com as vendas da sua loja. Valores de exemplo: troque pelos seus.'
ws.column_dimensions['A'].width=46;ws.column_dimensions['B'].width=18
for r,(a,v,fm,inp) in enumerate([('Vendas de dezembro de 2025 (R$)',60000,M,1),('Vendas de janeiro de 2026 (R$)',39000,M,1),('Vendas de dezembro de 2026 (R$)',70000,M,1),('Dias de loja aberta em janeiro de 2027',26,'0',1),('Janeiro ÷ dezembro (queda da minha loja)','=B6/B5','0%',0),('Janeiro de 2027 previsto (R$)','=B7*B9',M,0),('Meta por dia (R$)','=B10/B8',M,0),('Meta por semana de 6 dias (R$)','=B11*6',M,0)],5):
    ws[f'A{r}']=a;ws[f'B{r}']=v;ws[f'B{r}'].number_format=fm
    if inp: ws[f'B{r}'].font=IN
    else: ws[f'B{r}'].font=BD
hs=['Semana','Previsto (R$)','Vendido (R$)','Diferença (R$)','Situação']
for i,h in enumerate(hs,1):
    c=ws.cell(15,i,h);c.fill=H;c.font=W;ws.column_dimensions[c.column_letter].width=max(ws.column_dimensions[c.column_letter].width or 0,18)
for k in range(5):
    r=16+k;ws[f'A{r}']=f'Semana {k+1}';ws[f'B{r}']='=$B$12';ws[f'C{r}'].font=IN
    ws[f'D{r}']=f'=IF(C{r}="","",C{r}-B{r})';ws[f'E{r}']=f'=IF(C{r}="","",IF(D{r}>=0,"Acima da previsão","Abaixo: segure compras e revise a escala"))'
    for c in 'BCD': ws[f'{c}{r}'].number_format=M
ws['A22']='Exemplo: 39.000 ÷ 60.000 = 65%. 70.000 × 65% = 45.500 em janeiro. 45.500 ÷ 26 dias = 1.750 por dia.'
ws['A23']='Na prática: ajuste as compras e a escala de janeiro para a venda prevista, não para a de dezembro. Confira toda segunda-feira.'
wb.save('materiais/planilha-previsao-de-janeiro.xlsx')
# 3 cartão de dezembro (reel PARCELA)
wb=Workbook();ws=wb.active;ws.title='Cartao'
meses=[dt.date(2027,m,1) for m in range(1,13)]
cab(ws,'Mentor · Planilha do que entra em janeiro (vendas no cartão de crédito) — Clareza para decidir.','Uma linha por venda ou por total do dia. Preencha em azul. Exemplo: 1 parcela a cada 30 dias depois da venda; confira o prazo e a taxa da sua maquininha.',['Data da venda','Valor da venda (R$)','Parcelas','Taxa (%)','Valor líquido (R$)']+[m.strftime('%m/%Y') for m in meses],[14,16,10,10,16]+[12]*12,4)
ex=[(dt.date(2026,12,20),15000,1,0),(dt.date(2026,12,20),15000,3,0)]
col=lambda i: ws.cell(4,6+i).column_letter
for r in range(5,105):
    if r-5<len(ex):
        for c,x in zip('ABCD',ex[r-5]): ws[f'{c}{r}']=x
    ws[f'E{r}']=f'=IF(B{r}="","",B{r}*(1-D{r}))'
    for i,m in enumerate(meses):
        L=col(i);ws[f'{L}{r}']=f'=IF(OR(B{r}="",C{r}=""),"",E{r}/C{r}*SUMPRODUCT(--(TEXT(A{r}+30*ROW(INDIRECT("1:"&C{r})),"yyyymm")="{m.strftime("%Y%m")}")))'
        ws[f'{L}{r}'].number_format=M
    for c in 'ABCD': ws[f'{c}{r}'].font=IN
    ws[f'A{r}'].number_format=DT;ws[f'B{r}'].number_format=M;ws[f'E{r}'].number_format=M;ws[f'D{r}'].number_format='0.0%'
ws['A106']='Total por mês';ws['A106'].font=BD
for c in ['B','E']+[col(i) for i in range(12)]: ws[f'{c}106']=f'=SUM({c}5:{c}105)';ws[f'{c}106'].number_format=M;ws[f'{c}106'].font=BD
ws['A108']='Exemplo: R$ 30.000 no crédito em 20/12, metade em 1x e metade em 3x. Janeiro recebe 15.000 + 5.000 = 20.000; fevereiro 5.000; março 5.000 (antes das taxas).'
ws['A109']='Na prática: some o crédito parcelado de dezembro, separe o que cai em cada mês e pague as contas de janeiro com o que cai em janeiro.'
wb.save('materiais/planilha-cartao-de-dezembro.xlsx')
