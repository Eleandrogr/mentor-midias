import datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.worksheet.datavalidation import DataValidation
H=PatternFill('solid',fgColor='0984E3');W=Font(bold=True,color='FFFFFF');IN=Font(color='0984E3');BD=Font(bold=True);M='R$ #,##0.00';DT='dd/mm/yyyy'
def cab(ws,tit,sub,hs,larg,r):
    ws['A1']=tit;ws['A1'].font=Font(bold=True,size=13);ws['A2']=sub
    for i,h in enumerate(hs,1):
        c=ws.cell(r,i,h);c.fill=H;c.font=W;c.alignment=Alignment(wrap_text=True,vertical='center');ws.column_dimensions[c.column_letter].width=larg[i-1]
    ws.row_dimensions[r].height=48;ws.freeze_panes=ws.cell(r+1,2)
# 1 reajustes de janeiro (story REAJUSTE)
wb=Workbook();ws=wb.active;ws.title='Contratos'
cab(ws,'Mentor · Planilha dos reajustes dos contratos que eu pago — Clareza para decidir.','Uma linha por contrato. Preencha as colunas em azul. Linhas de exemplo: apague e use as suas. O índice acumulado você pega no site do IBGE (IPCA/INPC) ou da FGV (IGP-M) no mês do reajuste.',['Contrato','Fornecedor','Valor mensal hoje (R$)','Índice da cláusula','Mês do reajuste (1 a 12)','Índice acumulado 12 meses (%)','Valor novo (R$)','Diferença por mês (R$)','Diferença no ano (R$)','Situação'],[24,20,16,16,14,16,16,16,16,30],4)
mes=DataValidation(type='whole',operator='between',formula1='1',formula2='12');ws.add_data_validation(mes)
ex=[('Aluguel da loja','Fornecedor 1',3000,'IGP-M',1,None),('Sistema e internet','Fornecedor 2',400,'IPCA',1,None),('Limpeza','Fornecedor 3',900,'sem índice',None,None)]
for r in range(5,105):
    if r-5<len(ex):
        for c,x in zip('ACDEF',[ex[r-5][0],ex[r-5][2],ex[r-5][3],ex[r-5][4],ex[r-5][5]]):
            if x is not None: ws[f'{c}{r}']=x
        ws[f'B{r}']=ex[r-5][1]
    ws[f'G{r}']=f'=IF(OR(C{r}="",F{r}=""),"",ROUND(C{r}*(1+F{r}),2))'
    ws[f'H{r}']=f'=IF(G{r}="","",G{r}-C{r})'
    ws[f'I{r}']=f'=IF(H{r}="","",H{r}*12)'
    ws[f'J{r}']=f'=IF(A{r}="","",IF(E{r}="","Sem mês na cláusula: conferir o contrato",IF(F{r}="",IF(E{r}=MONTH(TODAY())+1-12*(MONTH(TODAY())=12),"Reajusta no próximo mês: buscar o índice","Aguardando o índice"),"Calculado: conferir com o boleto")))'
    for c in 'ABCDEF': ws[f'{c}{r}'].font=IN
    for c in 'CGHI': ws[f'{c}{r}'].number_format=M
    ws[f'F{r}'].number_format='0.00%';mes.add(f'E{r}')
w=wb.create_sheet('Resumo');w.column_dimensions['A'].width=46;w.column_dimensions['B'].width=18
for r,(a,f,fm) in enumerate([('Contratos cadastrados','=COUNTA(Contratos!A5:A104)','0'),('Reajustam em janeiro','=COUNTIF(Contratos!E5:E104,1)','0'),('Sem mês de reajuste na cláusula','=COUNTIFS(Contratos!A5:A104,"<>",Contratos!E5:E104,"")','0'),('Aumento por mês já calculado (R$)','=SUM(Contratos!H5:H104)',M),('Aumento no ano já calculado (R$)','=SUM(Contratos!I5:I104)',M)],3):
    w[f'A{r}']=a;w[f'B{r}']=f;w[f'B{r}'].number_format=fm
w['A1']='Resumo dos reajustes';w['A1'].font=BD
w['A10']='Na cláusula, procure: índice (IPCA, IGP-M, INPC), mês de aniversário e se há teto ou negociação.'
w['A11']='Os contratos e valores de exemplo são ilustrativos. Confira sempre o texto do seu contrato.'
wb.save('materiais/planilha-reajustes-de-janeiro.xlsx')
# 2 11 horas entre jornadas (carrossel DESCANSO)
wb=Workbook();ws=wb.active;ws.title='Escala'
cab(ws,'Mentor · Planilha das 11 horas entre jornadas — Clareza para decidir.','Uma linha por pessoa e dia. Preencha em azul: data e hora de saída, data e hora de volta. CLT, art. 66: mínimo de 11 horas consecutivas entre duas jornadas. Linhas de exemplo.',['Funcionário','Data da saída','Hora da saída','Data da volta','Hora da volta','Horas de descanso','Hora mínima de volta','Situação'],[22,14,12,14,12,16,20,36],4)
ex=[('Funcionário 1',dt.date(2026,12,23),dt.time(22,0),dt.date(2026,12,24),dt.time(7,0)),('Funcionário 2',dt.date(2026,12,23),dt.time(18,0),dt.date(2026,12,24),dt.time(7,0))]
for r in range(5,205):
    if r-5<len(ex):
        for c,x in zip('ABCDE',ex[r-5]): ws[f'{c}{r}']=x
    ws[f'F{r}']=f'=IF(OR(B{r}="",C{r}="",D{r}="",E{r}=""),"",ROUND(((D{r}+E{r})-(B{r}+C{r}))*24,2))'
    ws[f'G{r}']=f'=IF(OR(B{r}="",C{r}=""),"",B{r}+C{r}+11/24)'
    ws[f'H{r}']=f'=IF(F{r}="","",IF(F{r}>=11,"OK: 11 horas ou mais","Faltam "&ROUND(11-F{r},1)&" h: mudar o turno"))'
    for c in 'ABCDE': ws[f'{c}{r}'].font=IN
    ws[f'B{r}'].number_format=DT;ws[f'D{r}'].number_format=DT;ws[f'C{r}'].number_format='hh:mm';ws[f'E{r}'].number_format='hh:mm'
    ws[f'F{r}'].number_format='0.0';ws[f'G{r}'].number_format='dd/mm hh:mm'
w=wb.create_sheet('Resumo');w.column_dimensions['A'].width=46;w.column_dimensions['B'].width=14
w['A1']='Resumo da escala';w['A1'].font=BD
w['A3']='Linhas com menos de 11 horas';w['B3']='=COUNTIF(Escala!H5:H204,"Faltam*")'
w['A4']='Linhas OK';w['B4']='=COUNTIF(Escala!H5:H204,"OK*")'
for i,t in enumerate(['Regra: entre duas jornadas, no mínimo 11 horas consecutivas de descanso (CLT, art. 66).','Hora extra: até 2 por dia, por acordo ou convenção, com no mínimo 50% a mais (CLT, art. 59, caput e § 1º).','Quem fecha a loja não abre no dia seguinte: divida a equipe em dois turnos.','A convenção coletiva da sua categoria pode ter regra própria. Confirme a escala com o contador.'],6): w[f'A{i}']=t
wb.save('materiais/planilha-11-horas-entre-jornadas.xlsx')
# 3 caixa do Natal (reel SOBRA)
wb=Workbook();ws=wb.active;ws.title='Caixa'
cab(ws,'Mentor · Planilha do caixa do Natal: quanto é meu — Clareza para decidir.','Uma linha por dia. Preencha em azul as vendas do dia e os percentuais no topo. Valores de exemplo: use os da sua loja.',['Data','Vendas do dia (R$)','Vendas no cartão (R$)','Mercadoria para repor (R$)','Imposto (R$)','Taxa do cartão (R$)','Separar hoje (R$)','Sobra antes das contas fixas (R$)'],[13,16,16,18,14,14,16,20],8)
for r,(a,v) in enumerate([('Custo da mercadoria (% da venda)',0.60),('Imposto sobre a venda (%)',0.06),('Taxa média do cartão (% do que passou no cartão)',0.03)],4):
    ws[f'A{r}']=a;ws[f'D{r}']=v;ws[f'D{r}'].number_format='0.00%';ws[f'D{r}'].font=IN
ws.freeze_panes='B9'
ex=[(dt.date(2026,12,23),10000,10000)]
for r in range(9,49):
    if r-9<len(ex):
        for c,x in zip('ABC',ex[r-9]): ws[f'{c}{r}']=x
    ws[f'D{r}']=f'=IF(B{r}="","",ROUND(B{r}*$D$4,2))'
    ws[f'E{r}']=f'=IF(B{r}="","",ROUND(B{r}*$D$5,2))'
    ws[f'F{r}']=f'=IF(B{r}="","",ROUND(C{r}*$D$6,2))'
    ws[f'G{r}']=f'=IF(B{r}="","",D{r}+E{r}+F{r})'
    ws[f'H{r}']=f'=IF(B{r}="","",B{r}-G{r})'
    for c in 'ABC': ws[f'{c}{r}'].font=IN
    ws[f'A{r}'].number_format=DT
    for c in 'BCDEFGH': ws[f'{c}{r}'].number_format=M
ws['A50']='Total'
for c in 'BCDEFGH': ws[f'{c}50']=f'=SUM({c}9:{c}49)';ws[f'{c}50'].number_format=M;ws[f'{c}50'].font=BD
ws['A50'].font=BD
for i,t in enumerate(['Exemplo: R$ 10.000 vendidos, 60% de mercadoria, 6% de imposto e 3% de taxa = sobra de R$ 3.100 antes das contas fixas.','O imposto do Simples tem alíquota própria para cada empresa: confirme o seu percentual com o contador.','Na prática: no fim de cada dia, transfira a coluna G para uma conta separada e retire só o que sobrou.'],52): ws[f'A{i}']=t
wb.save('materiais/planilha-caixa-do-natal.xlsx')
