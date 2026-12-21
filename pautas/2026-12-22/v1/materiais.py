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
# 1 encomendas (story RETIRADA)
wb=Workbook();ws=wb.active;ws.title='Encomendas'
cab(ws,'Mentor · Planilha das encomendas de Natal — Clareza para decidir.','Uma linha por encomenda. Preencha as colunas em azul. Linhas de exemplo: apague e use as suas.',['Cliente','Telefone','Encomenda','Valor total (R$)','Já pagou (R$)','Falta pagar (R$)','Data combinada para retirar','Mensagem enviada? (Sim/Não)','Retirou? (Sim/Não)','Situação'],[22,16,24,14,14,14,18,16,14,30],4)
ex=[('Cliente 1','(00) 00000-0000','Cesta de Natal',180,90,None,'Sim','Não'),('Cliente 2','(00) 00000-0000','Kit presente',120,120,dt.date(2026,12,24),'Sim','Não'),('Cliente 3','(00) 00000-0000','Peça ajustada',260,100,None,'Não','Não')]
sn=DataValidation(type='list',formula1='"Sim,Não"');ws.add_data_validation(sn)
for r in range(5,305):
    if r-5<len(ex):
        a,t,e,v,p,d,m,rt=ex[r-5]
        for c,x in zip('ABCDEGHI',(a,t,e,v,p,d,m,rt)):
            if x is not None: ws[f'{c}{r}']=x
    ws[f'F{r}']=f'=IF(D{r}="","",D{r}-E{r})'
    ws[f'J{r}']=f'=IF(A{r}="","",IF(I{r}="Sim","Entregue",IF(G{r}="",IF(H{r}="Sim","Sem data: ligar","Sem data: mandar mensagem hoje"),IF(G{r}<TODAY(),"Passou da data: ligar","Combinado"))))'
    for c in 'ABCDEGHI': ws[f'{c}{r}'].font=IN
    for c in 'DEF': ws[f'{c}{r}'].number_format=M
    ws[f'G{r}'].number_format=DT;sn.add(f'H{r}');sn.add(f'I{r}')
w=wb.create_sheet('Resumo');w.column_dimensions['A'].width=40;w.column_dimensions['B'].width=18
for r,(a,f,fm) in enumerate([('Encomendas sem retirar','=COUNTIFS(Encomendas!A5:A304,"<>",Encomendas!I5:I304,"<>Sim")','0'),('Sem data para retirar','=COUNTIF(Encomendas!J5:J304,"Sem data*")','0'),('Passaram da data','=COUNTIF(Encomendas!J5:J304,"Passou*")','0'),('Falta receber (R$)','=SUMIFS(Encomendas!F5:F304,Encomendas!I5:I304,"<>Sim")',M)],3):
    w[f'A{r}']=a;w[f'B{r}']=f;w[f'B{r}'].number_format=fm
w['A1']='Resumo das encomendas';w['A1'].font=BD
w['A8']='Mensagem pronta (troque o que está entre colchetes):'
w['A9']='Oi, [nome]. Sua encomenda [encomenda] está pronta. Você pode buscar [dia] entre [horário]? Falta pagar R$ [valor].'
wb.save('materiais/planilha-encomendas-de-natal.xlsx')
# 2 quitação antecipada (carrossel QUITAR)
wb=Workbook();ws=wb.active;ws.title='Quitação'
cab(ws,'Mentor · Planilha da quitação antecipada do carnê — Clareza para decidir.','Preencha as células em azul. Valores de exemplo. CDC, art. 52, § 2º: redução proporcional dos juros.',['Parcela','Vencimento','Valor da parcela (R$)','Meses até o vencimento','Valor hoje (R$)','Desconto (R$)'],[12,16,20,18,18,16],7)
for r,(a,b,f) in enumerate([('Data da quitação',dt.date(2027,1,5),DT),('Juros do carnê (% ao mês)',0.03,'0.00%')],4):
    ws[f'A{r}']=a;ws[f'C{r}']=b;ws[f'C{r}'].number_format=f;ws[f'C{r}'].font=IN
ws.row_dimensions[7].height=48
for i,r in enumerate(range(8,32)):
    if i<4:
        ws[f'A{r}']=i+1;ws[f'B{r}']=dt.date(2027,1,5)+dt.timedelta(days=30*(i+1));ws[f'C{r}']=200
    ws[f'D{r}']=f'=IF(B{r}="","",MAX(0,(B{r}-$C$4)/30))'
    ws[f'E{r}']=f'=IF(B{r}="","",ROUND(C{r}/(1+$C$5)^D{r},2))'
    ws[f'F{r}']=f'=IF(B{r}="","",C{r}-E{r})'
    for c in 'ABC': ws[f'{c}{r}'].font=IN
    ws[f'B{r}'].number_format=DT;ws[f'D{r}'].number_format='0.00'
    for c in 'CEF': ws[f'{c}{r}'].number_format=M
ws['A33']='Total';ws['C33']='=SUM(C8:C31)';ws['E33']='=SUM(E8:E31)';ws['F33']='=SUM(F8:F31)'
for c in 'ACEF': ws[f'{c}33'].font=BD
for c in 'CEF': ws[f'{c}33'].number_format=M
for i,t in enumerate(['Como ler: cada parcela volta para hoje pela taxa do carnê, pelos meses que faltam (dias ÷ 30).','Quitação parcial: preencha só as parcelas que o cliente vai pagar agora.','Entregue a conta por escrito e dê recibo de quitação.','Esta conta é uma estimativa. Confirme com o contador a taxa e a forma de cálculo do seu contrato.'],35): ws[f'A{i}']=t
wb.save('materiais/planilha-quitacao-antecipada.xlsx')
# 3 perdas (reel PERDA)
wb=Workbook();ws=wb.active;ws.title='Perdas'
cab(ws,'Mentor · Planilha de perdas e quebras — Clareza para decidir.','Uma linha por peça que quebrou, venceu ou sumiu. Preencha as colunas em azul. Linhas de exemplo.',['Data','Produto','Quantidade','Custo unitário (R$)','Motivo','Custo da perda (R$)','Baixa no estoque? (Sim/Não)'],[13,28,12,16,16,18,18],4)
mt=DataValidation(type='list',formula1='"Quebrou,Venceu,Sumiu,Uso da loja,Outro"');ws.add_data_validation(mt)
sn=DataValidation(type='list',formula1='"Sim,Não"');ws.add_data_validation(sn)
ex=[(dt.date(2026,12,21),'Peça de exemplo A',1,40,'Sumiu','Não'),(dt.date(2026,12,21),'Produto de exemplo B',2,12.5,'Quebrou','Sim')]
for r in range(5,505):
    if r-5<len(ex):
        for c,x in zip('ABCDEG',ex[r-5]): ws[f'{c}{r}']=x
    ws[f'F{r}']=f'=IF(OR(C{r}="",D{r}=""),"",C{r}*D{r})'
    for c in 'ABCDEG': ws[f'{c}{r}'].font=IN
    ws[f'A{r}'].number_format=DT
    for c in 'DF': ws[f'{c}{r}'].number_format=M
    mt.add(f'E{r}');sn.add(f'G{r}')
w=wb.create_sheet('Resumo');cab(w,'Resumo e conta de reposição','Preencha o lucro da loja em azul.',['Motivo','Custo das perdas (R$)'],[30,22],4)
for r,m in enumerate(['Quebrou','Venceu','Sumiu','Uso da loja','Outro'],5):
    w[f'A{r}']=m;w[f'B{r}']=f'=SUMIFS(Perdas!F5:F504,Perdas!E5:E504,A{r})';w[f'B{r}'].number_format=M
w['A10']='Total';w['B10']='=SUM(B5:B9)';w['B10'].number_format=M;w['A10'].font=w['B10'].font=BD
w['A12']='Lucro da loja em cada venda (%)';w['B12']=0.10;w['B12'].number_format='0.0%';w['B12'].font=IN
w['A13']='Venda para repor as perdas (R$)';w['B13']='=IF(B12=0,"",B10/B12)';w['B13'].number_format=M;w['A13'].font=w['B13'].font=BD
w['A15']='Não sabe o lucro? Use o lucro do último mês ÷ a venda do último mês. Exemplo: 10%.'
w['A16']='Sem baixa no estoque, o sistema mostra peça que não existe. Marque a coluna G.'
wb.save('materiais/planilha-perdas-e-quebras.xlsx')
