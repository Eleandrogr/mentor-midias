import datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.worksheet.datavalidation import DataValidation
H=PatternFill('solid',fgColor='0984E3');W=Font(bold=True,color='FFFFFF');IN=Font(color='0984E3');BD=Font(bold=True);M='R$ #,##0.00';DT='dd/mm/yyyy';PC='0.0%'
def cab(ws,r,hs,larg):
    for i,(h,w) in enumerate(zip(hs,larg),1):
        c=ws.cell(r,i,h);c.fill=H;c.font=W;c.alignment=Alignment(wrap_text=True,vertical='center');ws.column_dimensions[c.column_letter].width=w
    ws.row_dimensions[r].height=48;ws.freeze_panes=ws.cell(r+1,1)
def tit(ws,a,b):
    ws['A1']=a;ws['A1'].font=Font(bold=True,size=13);ws['A2']=b
# 1 orçamentos em aberto (story ORÇAMENTO)
wb=Workbook();ws=wb.active;ws.title='Orçamentos'
tit(ws,'Mentor · Planilha dos orçamentos em aberto — Clareza para decidir.','Preencha em azul. Uma linha por orçamento. Situação: Aberto, Fechou ou Perdeu. A coluna Ação usa a data de hoje do computador. Linhas 5 a 7 são exemplo: apague e use as suas.')
cab(ws,4,['Cliente','Telefone ou WhatsApp','Enviado em','Valor (R$)','Situação','Dias desde o envio','Ação','Retornei em','Motivo (se perdeu)'],[26,20,14,14,12,12,30,14,30])
dv=DataValidation(type='list',formula1='"Aberto,Fechou,Perdeu"',allow_blank=True);ws.add_data_validation(dv)
N=304
for r in range(5,N+1):
    ws[f'F{r}']=f'=IF(C{r}="","",TODAY()-C{r})'
    ws[f'G{r}']=f'=IF(OR(C{r}="",E{r}<>"Aberto"),"",IF(H{r}<>"","Já chamei: aguardar resposta",IF(F{r}>=7,"Chamar esta semana","Esperar até "&TEXT(C{r}+7,"dd/mm"))))'
    for c in 'ABCDEHI': ws[f'{c}{r}'].font=IN
    ws[f'C{r}'].number_format=DT;ws[f'H{r}'].number_format=DT;ws[f'D{r}'].number_format=M
    dv.add(f'E{r}')
for r,(n,d,v,s,mo) in enumerate([('Cliente exemplo 1',dt.date(2026,12,3),2400,'Aberto',''),('Cliente exemplo 2',dt.date(2026,12,9),850,'Fechou',''),('Cliente exemplo 3',dt.date(2026,12,15),1300,'Perdeu','Preço')],5):
    ws[f'A{r}']=n;ws[f'C{r}']=d;ws[f'D{r}']=v;ws[f'E{r}']=s;ws[f'I{r}']=mo
s=wb.create_sheet('Resumo');s.column_dimensions['A'].width=34;s.column_dimensions['B'].width=18
s['A1']='Resumo dos orçamentos';s['A1'].font=BD
R=f'Orçamentos!E5:E{N}'
for i,(a,f,fmt) in enumerate([('Enviados',f'=COUNTA(Orçamentos!C5:C{N})','0'),('Fecharam',f'=COUNTIF({R},"Fechou")','0'),('Perdidos',f'=COUNTIF({R},"Perdeu")','0'),('Sem resposta (Aberto)',f'=COUNTIF({R},"Aberto")','0'),('Taxa de fechamento','=IFERROR(B4/B3,"")',PC),('Valor em aberto (R$)',f'=SUMIF({R},"Aberto",Orçamentos!D5:D{N})',M),('Para chamar esta semana',f'=COUNTIF(Orçamentos!G5:G{N},"Chamar esta semana")','0')],3):
    s[f'A{i}']=a;s[f'B{i}']=f;s[f'B{i}'].number_format=fmt
s['A11']='Na prática: 1) liste quem não respondeu; 2) mande uma mensagem até sexta; 3) anote o motivo de quem disse não.'
s['A12']='Mensagem pronta (edite): "Oi, [nome]. Te mandei o orçamento de [item] em dezembro. Ficou alguma dúvida? Posso ajustar algo para você?"'
wb.save('materiais/planilha-orcamentos-em-aberto.xlsx')
# 2 folha com o mínimo de 2027 (carrossel MÍNIMO)
wb=Workbook();ws=wb.active;ws.title='Folha 2027'
tit(ws,'Mentor · Planilha da folha com o salário mínimo de 2027 — Clareza para decidir.','Preencha em azul. Novo salário = o maior entre o salário atual, o mínimo de 2027 e o piso da sua categoria (convenção coletiva). Linhas 7 a 9 são exemplo.')
ws['A3']='Salário mínimo de 2026 (R$):';ws['E3']=1621
ws['A4']='Salário mínimo a partir de 1º/01/2027 (R$):';ws['E4']=1743
for c in ('E3','E4'): ws[c].number_format=M;ws[c].font=IN
cab(ws,6,['Funcionário','Função','Salário atual (R$)','Piso da categoria (R$)','Novo salário em janeiro (R$)','Diferença por mês (R$)','Precisa ajustar?'],[26,20,16,18,20,18,26])
N=106
for r in range(7,N+1):
    ws[f'E{r}']=f'=IF(C{r}="","",MAX(C{r},$E$4,IF(D{r}="",0,D{r})))'
    ws[f'F{r}']=f'=IF(C{r}="","",E{r}-C{r})'
    ws[f'G{r}']=f'=IF(C{r}="","",IF(F{r}>0,"Sim: ajustar a folha de janeiro","Não"))'
    for c in 'ABCD': ws[f'{c}{r}'].font=IN
    for c in 'CDEF': ws[f'{c}{r}'].number_format=M
for r,n in zip(range(7,10),['Funcionário exemplo 1','Funcionário exemplo 2','Funcionário exemplo 3']): ws[f'A{r}']=n;ws[f'C{r}']=1621
r=N+2
for i,(a,f) in enumerate([('Folha atual por mês (R$)',f'=SUM(C7:C{N})'),('Folha de janeiro de 2027 por mês (R$)',f'=SUM(E7:E{N})'),('Diferença por mês (R$)',f'=SUM(F7:F{N})'),('Diferença em 2027 com o 13º (× 13) (R$)',f'=SUM(F7:F{N})*13')]):
    ws[f'A{r+i}']=a;ws[f'E{r+i}']=f;ws[f'E{r+i}'].number_format=M;ws[f'A{r+i}'].font=BD;ws[f'E{r+i}'].font=BD
ws[f'A{r+5}']='Exemplo: 3 pessoas no mínimo. 3 × 1.621 = 4.863; 3 × 1.743 = 5.229; +366 por mês; com o 13º, +4.758 em 2027. Fora encargos (INSS, FGTS) e férias.'
ws[f'A{r+6}']='Fontes: Decreto nº 13.219/2026 — https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/decreto/d13219.htm · Decreto nº 12.797/2025 — https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/decreto/d12797.htm'
ws[f'A{r+7}']='Material informativo. Confirme com o contador o piso da sua categoria e os encargos.'
wb.save('materiais/planilha-folha-minimo-2027.xlsx')
# 3 compra de janeiro (reel COMPRA)
wb=Workbook();ws=wb.active;ws.title='Compra de janeiro'
tit(ws,'Mentor · Planilha da compra de janeiro — Clareza para decidir.','Preencha em azul. A compra sugerida usa a venda do janeiro passado (com o ajuste de crescimento), não a de dezembro. Linhas 7 a 9 são exemplo.')
ws['A3']='Ajuste de crescimento sobre o janeiro passado:';ws['F3']=0;ws['F3'].number_format=PC;ws['F3'].font=IN
ws['A4']='Folga de segurança sobre a previsão:';ws['F4']=0;ws['F4'].number_format=PC;ws['F4'].font=IN
cab(ws,6,['Item','Vendi em dezembro de 2026 (un.)','Vendi em janeiro de 2026 (un.)','Tenho hoje (un.)','Previsão para janeiro de 2027 (un.)','Compra sugerida (un.)','Se comprasse igual a dezembro, sobrariam (un., fora o que já tenho)'],[28,18,18,14,18,16,22])
N=306
for r in range(7,N+1):
    ws[f'E{r}']=f'=IF(C{r}="","",ROUND(C{r}*(1+$F$3),0))'
    ws[f'F{r}']=f'=IF(E{r}="","",MAX(0,ROUNDUP(E{r}*(1+$F$4),0)-IF(D{r}="",0,D{r})))'
    ws[f'G{r}']=f'=IF(OR(B{r}="",E{r}=""),"",MAX(0,B{r}-E{r}))'
    for c in 'ABCD': ws[f'{c}{r}'].font=IN
for r,(n,a,b,c) in enumerate([('Item exemplo A',200,90,30),('Item exemplo B',80,50,10),('Item exemplo C',40,35,40)],7):
    ws[f'A{r}']=n;ws[f'B{r}']=a;ws[f'C{r}']=b;ws[f'D{r}']=c
ws[f'A{N+2}']='Exemplo do vídeo (item A): dezembro 200, janeiro passado 90, tenho 30. Compro 60, não 200. Comprando 200, sobrariam 110 (sem contar os 30 que já tenho).'
ws[f'A{N+3}']='Na prática: 1) veja quanto vendeu no janeiro passado; 2) desconte o que já tem; 3) compre só a diferença.'
wb.save('materiais/planilha-compra-de-janeiro.xlsx')
print('ok')
