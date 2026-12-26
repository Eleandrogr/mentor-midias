import datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
H=PatternFill('solid',fgColor='0984E3');W=Font(bold=True,color='FFFFFF');IN=Font(color='0984E3');BD=Font(bold=True);M='R$ #,##0.00';DT='dd/mm/yyyy';PC='0.00%'
def cab(ws,r,hs,larg):
    for i,(h,w) in enumerate(zip(hs,larg),1):
        c=ws.cell(r,i,h);c.fill=H;c.font=W;c.alignment=Alignment(wrap_text=True,vertical='center');ws.column_dimensions[c.column_letter].width=w
    ws.row_dimensions[r].height=48;ws.freeze_panes=ws.cell(r+1,1)
# 1 cheques pré-datados (story CHEQUE)
wb=Workbook();ws=wb.active;ws.title='Cheques'
ws['A1']='Mentor · Planilha dos cheques pré-datados — Clareza para decidir.';ws['A1'].font=Font(bold=True,size=13)
ws['A2']='Preencha em azul. Uma linha por cheque. A coluna Situação usa a data de hoje do computador. Linha 5 é exemplo: apague e use as suas.'
cab(ws,4,['Cliente (emitente)','Banco e nº do cheque','Valor (R$)','Recebido em','Bom para (data combinada)','Dias até a data','Situação','Depositado em','Depositou antes?'],[28,22,14,14,18,12,40,14,22])
for r in range(5,205):
    ws[f'F{r}']=f'=IF(E{r}="","",E{r}-TODAY())'
    ws[f'G{r}']=f'=IF(E{r}="","",IF(H{r}<>"","Depositado",IF(E{r}>TODAY(),"Guardar: depositar em "&TEXT(E{r},"dd/mm/yyyy"),"Pode depositar")))'
    ws[f'I{r}']=f'=IF(OR(H{r}="",E{r}=""),"",IF(H{r}<E{r},"Sim: antes da data combinada","Não"))'
    for c in 'ABCDEH': ws[f'{c}{r}'].font=IN
    for c in 'DEH': ws[f'{c}{r}'].number_format=DT
    ws[f'C{r}'].number_format=M
for c,v in zip('ABCDE',['Cliente exemplo','Banco X · 000123',1200,dt.date(2026,12,20),dt.date(2027,1,15)]): ws[f'{c}5']=v
s=wb.create_sheet('Por semana')
s['A1']='Quanto entra em cheque em cada semana (pela data combinada)';s['A1'].font=BD
cab(s,3,['Semana começa em','Semana termina em','Total em cheques (R$)'],[18,18,22])
for k in range(12):
    r=4+k
    s[f'A{r}']=dt.date(2026,12,28)+dt.timedelta(days=7*k) if k==0 else f'=A{r-1}+7'
    s[f'B{r}']=f'=A{r}+6';s[f'C{r}']=f'=SUMIFS(Cheques!C:C,Cheques!E:E,">="&A{r},Cheques!E:E,"<="&B{r})'
    s[f'A{r}'].number_format=DT;s[f'B{r}'].number_format=DT;s[f'C{r}'].number_format=M
s['A4'].font=IN
ws['A207']='Lembretes';ws['A207'].font=BD
for i,t in enumerate(['O cheque é pagável à vista: se for depositado antes, o banco paga (Lei 7.357/1985, art. 32).','Depositar antes da data combinada caracteriza dano moral (STJ, Súmula 370).','Fontes: https://planalto.gov.br/ccivil_03/leis/L7357.htm · https://arquivocidadao.stj.jus.br/index.php/sumula-370?sf_culture=pt_BR','Material informativo. Confirme o seu caso com o contador ou um advogado.'],208): ws[f'A{i}']=t
wb.save('materiais/planilha-cheques-pre-datados.xlsx')
# 2 crescimento real (carrossel CRESCI)
wb=Workbook();ws=wb.active;ws.title='Crescimento real'
ws['A1']='Mentor · Planilha do crescimento real (vendas × inflação) — Clareza para decidir.';ws['A1'].font=Font(bold=True,size=13)
ws['A2']='Preencha em azul. O IPCA de 12 meses vem do IBGE: em janeiro, troque pelo número de dezembro. Valores de exemplo: apague e use os seus.'
ws['A3']='IPCA em 12 meses (IBGE, até novembro de 2026)';ws['E3']=0.0482;ws['E3'].number_format=PC;ws['E3'].font=IN
cab(ws,5,['Mês','Vendas 2025 (R$)','Vendas 2026 (R$)','Crescimento no caixa','2025 corrigido pela inflação (R$)','Crescimento real','Faltou ou sobrou (R$)'],[12,18,18,16,22,16,20])
meses=['Jan','Fev','Mar','Abr','Mai','Jun','Jul','Ago','Set','Out','Nov','Dez']
for k,m in enumerate(meses):
    r=6+k;ws[f'A{r}']=m
    ws[f'D{r}']=f'=IF(OR(B{r}="",C{r}=""),"",C{r}/B{r}-1)'
    ws[f'E{r}']=f'=IF(B{r}="","",B{r}*(1+$E$3))'
    ws[f'F{r}']=f'=IF(OR(C{r}="",E{r}=""),"",C{r}/E{r}-1)'
    ws[f'G{r}']=f'=IF(OR(C{r}="",E{r}=""),"",C{r}-E{r})'
    for c in 'BC': ws[f'{c}{r}'].font=IN;ws[f'{c}{r}'].number_format=M
    for c in 'EG': ws[f'{c}{r}'].number_format=M
    for c in 'DF': ws[f'{c}{r}'].number_format=PC
    v25=500000/12; ws[f'B{r}']=round(v25,2); ws[f'C{r}']=round(520000/12,2)
r=18;ws[f'A{r}']='Ano';ws[f'A{r}'].font=BD
ws['B18']='=SUM(B6:B17)';ws['C18']='=SUM(C6:C17)';ws['D18']='=C18/B18-1';ws['E18']='=B18*(1+$E$3)';ws['F18']='=C18/E18-1';ws['G18']='=C18-E18'
for c in 'BCEG': ws[f'{c}18'].number_format=M;ws[f'{c}18'].font=BD
for c in 'DF': ws[f'{c}18'].number_format=PC;ws[f'{c}18'].font=BD
ws['A20']='Exemplo: 500.000 em 2025 × 1,0482 = 524.100 para empatar. Vendi 520.000 (+4,0% no caixa): crescimento real de −0,8%; faltaram 4.100.'
ws['A21']='Simplificação: aplica o IPCA de 12 meses a todos os meses. Para cada mês, o certo é o IPCA acumulado entre o mesmo mês de 2025 e de 2026.'
ws['A22']='Fonte: IBGE, IPCA de novembro de 2026 — https://ftp.ibge.gov.br/Precos_Indices_de_Precos_ao_Consumidor/IPCA/Fasciculo_Indicadores_IBGE/ipca-inpc_202611caderno.pdf'
wb.save('materiais/planilha-crescimento-real.xlsx')
# 3 melhores clientes (reel CLIENTES)
wb=Workbook();ws=wb.active;ws.title='Clientes'
ws['A1']='Mentor · Planilha dos melhores clientes do ano — Clareza para decidir.';ws['A1'].font=Font(bold=True,size=13)
ws['A2']='Preencha em azul: uma linha por cliente com o total que ele comprou em 2026. A planilha ordena, mostra a parte de cada um na venda e marca os 10 primeiros. Linhas 5 a 7 são exemplo.'
cab(ws,4,['Cliente','Telefone ou WhatsApp','Total comprado em 2026 (R$)','Nº de compras','Última compra','Posição','% da venda','% acumulado','Está nos 10 primeiros?','Mensagem enviada em'],[28,20,20,12,14,10,12,14,18,18])
N=504
for r in range(5,N+1):
    ws[f'F{r}']=f'=IF(C{r}="","",RANK(C{r},$C$5:$C${N})+COUNTIF($C$5:C{r},C{r})-1)'
    ws[f'G{r}']=f'=IF(C{r}="","",C{r}/SUM($C$5:$C${N}))'
    ws[f'H{r}']=f'=IF(C{r}="","",SUMIF($F$5:$F${N},"<="&F{r},$C$5:$C${N})/SUM($C$5:$C${N}))'
    ws[f'I{r}']=f'=IF(F{r}="","",IF(F{r}<=10,"Sim: chamar em janeiro",""))'
    for c in 'ABCDEJ': ws[f'{c}{r}'].font=IN
    ws[f'C{r}'].number_format=M;ws[f'E{r}'].number_format=DT;ws[f'J{r}'].number_format=DT
    for c in 'GH': ws[f'{c}{r}'].number_format=PC
for r,(n,v,q) in enumerate([('Cliente A (exemplo)',18400,14),('Cliente B (exemplo)',15100,9),('Cliente C (exemplo)',12900,11)],5):
    ws[f'A{r}']=n;ws[f'C{r}']=v;ws[f'D{r}']=q
t=wb.create_sheet('Top 10')
t['A1']='Os 10 primeiros (atualiza sozinho)';t['A1'].font=BD
cab(t,3,['Posição','Cliente','Total (R$)','Telefone'],[10,30,18,20])
for k in range(1,11):
    r=3+k;t[f'A{r}']=k
    t[f'B{r}']=f'=IFERROR(INDEX(Clientes!$A$5:$A${N},MATCH({k},Clientes!$F$5:$F${N},0)),"")'
    t[f'C{r}']=f'=IFERROR(INDEX(Clientes!$C$5:$C${N},MATCH({k},Clientes!$F$5:$F${N},0)),"")';t[f'C{r}'].number_format=M
    t[f'D{r}']=f'=IFERROR(INDEX(Clientes!$B$5:$B${N},MATCH({k},Clientes!$F$5:$F${N},0)),"")'
t['A15']='Soma dos 10 primeiros';t['C15']='=SUM(C4:C13)';t['C15'].number_format=M;t['C15'].font=BD
t['A16']='Parte da venda do ano';t['C16']='=IFERROR(C15/SUM(Clientes!C5:C504),"")';t['C16'].number_format=PC;t['C16'].font=BD
t['A18']='Mensagem pronta (edite): "Oi, [nome]. Obrigado por comprar com a gente em 2026. Quero te contar primeiro o que chega em janeiro."'
t['A19']='Na prática: some o que cada cliente comprou, ordene do maior para o menor e mande mensagem aos 10 primeiros na primeira semana de janeiro.'
wb.save('materiais/planilha-melhores-clientes.xlsx')
