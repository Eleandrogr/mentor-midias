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
def lista(ws,rng,ops):
    v=DataValidation(type='list',formula1='"'+','.join(ops)+'"',allow_blank=True);ws.add_data_validation(v);v.add(rng)
# 1 fiado
wb=Workbook();ws=wb.active;ws.title='Fiado'
cab(ws,'Mentor · Planilha das vendas fiadas — Clareza para decidir.','Uma linha por venda. Preencha as colunas em azul. Nomes e valores de exemplo.',['Nome completo','Telefone','Data da venda','Valor (R$)','Dia combinado para pagar','Confirmou por mensagem?','Já pagou (R$)','Falta receber (R$)','Situação'],[26,18,13,14,18,16,14,16,24],4)
ex=[('Cliente exemplo 1','(00) 00000-0000',dt.date(2026,12,18),120,dt.date(2027,1,5),'Sim',0),('Cliente exemplo 2','(00) 00000-0000',dt.date(2026,12,19),80,None,'Não',0),('Cliente exemplo 3',None,dt.date(2026,12,19),150,dt.date(2027,1,10),'Sim',50)]
for r in range(5,205):
    if r-5<len(ex):
        for c,x in zip('ABCDEFG',ex[r-5]): ws[f'{c}{r}']=x
    ws[f'H{r}']=f'=IF(D{r}="","",D{r}-G{r})'
    ws[f'I{r}']=f'=IF(D{r}="","",IF(H{r}<=0,"Pago",IF(B{r}="","Falta telefone",IF(E{r}="","Falta combinar o dia",IF(E{r}<TODAY(),"Vencido",IF(E{r}-TODAY()<=7,"Vence em até 7 dias","No prazo"))))))'
    for c in 'ABCDEFG': ws[f'{c}{r}'].font=IN
    for c in 'CE': ws[f'{c}{r}'].number_format=DT
    for c in 'DGH': ws[f'{c}{r}'].number_format=M
lista(ws,'F5:F204',['Sim','Não'])
w2=wb.create_sheet('Resumo');cab(w2,'Resumo','Calculado pela aba Fiado.',['Situação','Falta receber (R$)','Vendas'],[30,20,12],4)
for r,n in enumerate(['Vencido','Vence em até 7 dias','No prazo','Falta combinar o dia','Falta telefone'],5):
    w2[f'A{r}']=n;w2[f'B{r}']=f'=SUMIFS(Fiado!H5:H204,Fiado!I5:I204,A{r})';w2[f'C{r}']=f'=COUNTIFS(Fiado!I5:I204,A{r})';w2[f'B{r}'].number_format=M
w2['A10']='Total a receber';w2['B10']='=SUM(B5:B9)';w2['C10']='=SUM(C5:C9)';w2['B10'].number_format=M
for c in('A10','B10','C10'): w2[c].font=BD
w2['A12']='Mensagem pronta: "Oi, [nome]. Anotei sua compra de R$ [valor], para pagar dia [data]. Confere?"'
wb.save('materiais/planilha-vendas-fiadas.xlsx')
# 2 lucro por sócio
wb=Workbook();ws=wb.active;ws.title='Pagamentos'
cab(ws,'Mentor · Planilha do lucro por sócio — Clareza para decidir.','Uma empresa por arquivo. Lance em ordem de data. Preencha as colunas em azul. Valores de exemplo.',['Data do pagamento','Sócio','Lucro pago (R$)','De que ano é o lucro','Mês','Soma do sócio no mês (R$)','Retenção deste pagamento (R$)','Sócio recebe (R$)','Ainda cabe no mês sem reter (R$)'],[16,22,16,30,12,18,20,16,20],4)
F='De 2026 em diante';O='Até 2025, aprovado até 31/12/2025'
ex=[(dt.date(2026,12,5),'Sócio 1',30000,F),(dt.date(2026,12,20),'Sócio 1',30000,F),(dt.date(2026,12,20),'Sócio 2',50000,F)]
for r in range(5,205):
    if r-5<len(ex):
        for c,x in zip('ABCD',ex[r-5]): ws[f'{c}{r}']=x
    ws[f'E{r}']=f'=IF(A{r}="","",DATE(YEAR(A{r}),MONTH(A{r}),1))'
    ws[f'F{r}']=f'=IF(OR(C{r}="",D{r}<>Regra!$B$6),0,SUMIFS(C$5:C{r},B$5:B{r},B{r},E$5:E{r},E{r},D$5:D{r},Regra!$B$6))'
    prev='0' if r==5 else f'SUMIFS(G$4:G{r-1},B$4:B{r-1},B{r},E$4:E{r-1},E{r})'
    ws[f'G{r}']=f'=IF(F{r}>Regra!$B$4,ROUND(F{r}*Regra!$B$5,2)-{prev},0)'
    ws[f'H{r}']=f'=IF(C{r}="","",C{r}-G{r})'
    ws[f'I{r}']=f'=IF(OR(C{r}="",D{r}<>Regra!$B$6),"",MAX(0,Regra!$B$4-F{r}))'
    for c in 'ABCD': ws[f'{c}{r}'].font=IN
    ws[f'A{r}'].number_format=DT;ws[f'E{r}'].number_format='mm/yyyy'
    for c in 'CFGHI': ws[f'{c}{r}'].number_format=M
w=wb.create_sheet('Regra');w.column_dimensions['A'].width=96;w.column_dimensions['B'].width=34
w['A1']='Regra usada na conta (confira com o contador antes de pagar)';w['A1'].font=BD
for r,(a,b) in enumerate([('Limite por sócio, por mês, pago pela mesma empresa (R$)',50000),('Retenção sobre o valor todo, quando passa do limite',.1),('Lucro que entra na conta',F),('Lucro que pode ficar fora: resultado até 2025, distribuição aprovada até 31/12/2025, pago como no ato de aprovação',O)],4): w[f'A{r}']=a;w[f'B{r}']=b;w[f'A{r}'].alignment=Alignment(wrap_text=True)
w['B4'].number_format=M;w['B5'].number_format='0%'
for i,t in enumerate(['Fonte: Lei 15.270/2025, que incluiu o art. 6º-A na Lei 9.250/1995. Vale para sócio pessoa física residente no Brasil.','A retenção incide sobre o total do mês, não só sobre o que passou de R$ 50 mil (Receita Federal, Perguntas e Respostas, 2025).','Simples Nacional: a Receita entende que a retenção se aplica. Há ações na Justiça com decisões diferentes. Pergunte ao contador.','Quem soma mais de R$ 600 mil de renda no ano entra também na tributação mínima anual. Esta planilha não faz essa conta.','Pró-labore não é lucro: tem INSS e tabela própria de imposto de renda. Não lance aqui.'],9): w[f'A{i}']=t;w[f'A{i}'].alignment=Alignment(wrap_text=True)
v=DataValidation(type='list',formula1='Regra!$B$6:$B$7',allow_blank=True);ws.add_data_validation(v);v.add('D5:D204')
wb.save('materiais/planilha-lucro-por-socio.xlsx')
# 3 reservas
wb=Workbook();ws=wb.active;ws.title='Estoque'
cab(ws,'Mentor · Planilha das reservas — Clareza para decidir.','Conte tudo o que está na loja, com as reservas. Preencha as colunas em azul. Valores de exemplo.',['Produto','Tenho na loja (com as reservas)','Reservadas','Livres para vender','Aviso'],[30,20,14,16,32],4)
for r in range(5,105):
    if r<7:
        for c,x in zip('AB',[('Produto A',5),('Produto B',2)][r-5]): ws[f'{c}{r}']=x
    ws[f'C{r}']=f'=IF(A{r}="","",SUMIFS(Reservas!$D$5:$D$304,Reservas!$B$5:$B$304,A{r},Reservas!$G$5:$G$304,"Reservada"))'
    ws[f'D{r}']=f'=IF(A{r}="","",B{r}-C{r})'
    ws[f'E{r}']=f'=IF(A{r}="","",IF(D{r}<0,"Reservei mais do que tenho",IF(D{r}=0,"Não vender: tudo reservado","")))'
    for c in 'AB': ws[f'{c}{r}'].font=IN
rs=wb.create_sheet('Reservas')
cab(rs,'Reservas','Uma linha por reserva. Entregou? Mude a situação e baixe a peça na aba Estoque.',['Data','Produto','Cliente e telefone','Quantidade','Retira até','Sinal pago (R$)','Situação','Aviso'],[13,26,30,13,13,14,16,24],4)
ex=[('Ana',1),('João',1),('Bia',1)]
for r in range(5,305):
    if r-5<3:
        for c,x in zip('ABCDEFG',[dt.date(2026,12,19),'Produto A',ex[r-5][0]+' (exemplo)',1,dt.date(2026,12,24),0,'Reservada']): rs[f'{c}{r}']=x
    rs[f'H{r}']=f'=IF(OR(E{r}="",G{r}<>"Reservada"),"",IF(E{r}<TODAY(),"Passou do dia: ligar",IF(E{r}=TODAY(),"Retira hoje","")))'
    for c in 'ABCDEFG': rs[f'{c}{r}'].font=IN
    for c in 'AE': rs[f'{c}{r}'].number_format=DT
    rs[f'F{r}'].number_format=M
lista(rs,'G5:G304',['Reservada','Entregue','Cancelada'])
wb.save('materiais/planilha-reservas.xlsx')
