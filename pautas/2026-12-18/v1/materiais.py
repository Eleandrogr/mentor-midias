import sys
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.worksheet.datavalidation import DataValidation
from playwright.sync_api import sync_playwright
H=PatternFill('solid',fgColor='0984E3');W=Font(bold=True,color='FFFFFF');IN=Font(color='0984E3');BD=Font(bold=True);M='R$ #,##0.00'
def ini(tit,sub,hs,larg,r):
    wb=Workbook();ws=wb.active;ws['A1']=tit;ws['A1'].font=Font(bold=True,size=13);ws['A2']=sub
    for i,h in enumerate(hs,1):
        c=ws.cell(r,i,h);c.fill=H;c.font=W;c.alignment=Alignment(wrap_text=True,vertical='center')
        ws.column_dimensions[c.column_letter].width=larg[i-1]
    ws.row_dimensions[r].height=48
    return wb,ws
# mensalidades
wb,ws=ini('Mentor · Planilha das mensalidades — Clareza para decidir.','Preencha as colunas em azul com as 3 últimas faturas. Valores de exemplo.',['Mensalidade','Valor por mês (R$)','Quem usa','Alguém usou nos últimos 30 dias?','Tem multa para cancelar? (R$)','Total em 12 meses (R$)','O que fazer','Economia em 12 meses, menos a multa (R$)'],[28,16,20,20,20,18,22,24],4);ws.title='Mensalidades'
ex=[('App de entrega',90,'Ana','Sim',0),('Site antigo',60,'ninguém','Não',0),('Editor de fotos',55,'ninguém','Não',0),('Backup na nuvem',35,'todos','Sim',0)]
for r in range(5,30):
    if r-5<len(ex):
        for c,x in zip('ABCDE',ex[r-5]): ws[f'{c}{r}']=x
    ws[f'F{r}']=f'=IF(B{r}="","",B{r}*12)';ws[f'G{r}']=f'=IF(OR(B{r}="",D{r}=""),"",IF(D{r}="Sim","Manter",IF(N(E{r})>=B{r}*12,"Avaliar a multa","Cancelar")))'
    ws[f'H{r}']=f'=IF(G{r}="Cancelar",F{r}-N(E{r}),0)'
    for c in 'ABCDE': ws[f'{c}{r}'].font=IN
    for c in 'BEFH': ws[f'{c}{r}'].number_format=M
dv=DataValidation(type='list',formula1='"Sim,Não"');ws.add_data_validation(dv);dv.add('D5:D29')
ws['A31']='Total';ws['B31']='=SUM(B5:B29)';ws['F31']='=SUM(F5:F29)';ws['H31']='=SUM(H5:H29)'
for c in 'ABFH': ws[f'{c}31'].font=BD;ws[f'{c}31'].number_format=M
ws['A33']='Antes de cancelar: baixe os seus dados, leia a regra de cancelamento e guarde o comprovante.';ws.freeze_panes='B5'
wb.save('materiais/planilha-mensalidades-da-empresa.xlsx')
# grade
wb,ws=ini('Mentor · Planilha da grade por tamanho — Clareza para decidir.','Preencha as células em azul. Uma planilha por modelo de produto. Valores de exemplo.',['Tamanho','Comprei','Vendi','Sobrou','% da venda','Acabou?','Grade da próxima compra','Comprar agora (grade menos o que sobrou)'],[26,14,14,14,14,14,20,24],6);ws.title='Grade'
ws['A4']='Quantas peças quero ter no total';ws['B4']=60;ws['B4'].font=IN
for r,(t,c,v) in enumerate([('PP',12,4),('P',12,7),('M',12,12),('G',12,11),('GG',12,2),('',None,None),('',None,None)],7):
    ws[f'A{r}']=t or None;ws[f'B{r}']=c;ws[f'C{r}']=v
    ws[f'D{r}']=f'=IF(B{r}="","",B{r}-C{r})';ws[f'E{r}']=f'=IF(OR(C{r}="",$C$14=0),"",C{r}/$C$14)';ws[f'F{r}']=f'=IF(B{r}="","",IF(D{r}<=0,"Sim","Não"))'
    ws[f'G{r}']=f'=IF(E{r}="","",ROUND($B$4*E{r},0))';ws[f'H{r}']=f'=IF(G{r}="","",MAX(0,G{r}-D{r}))';ws[f'E{r}'].number_format='0%'
    for c in 'ABC': ws[f'{c}{r}'].font=IN
ws['A14']='Total'
for c in 'BCDGH': ws[f'{c}14']=f'=SUM({c}7:{c}13)'
for c in 'ABCDGH': ws[f'{c}14'].font=BD
ws['A16']='Tamanho que acabou antes do fim pode vender mais do que aparece aqui: se "Acabou?" é Sim, arredonde para cima.'
ws['A17']='O total pode variar 1 ou 2 peças por causa do arredondamento.'
wb.save('materiais/planilha-grade-por-tamanho.xlsx')
# checklist
css='''@page{size:A4;margin:0}body{margin:0;background:#fff;color:#1E272E;font-family:"Geist"}.pg{width:210mm;height:296mm;box-sizing:border-box;padding:16mm 18mm;display:flex;flex-direction:column}
h1{font:800 30pt "Saira";text-transform:uppercase;line-height:1;margin:9mm 0 3mm}h2{font:800 16pt "Saira";text-transform:uppercase;margin:6mm 0 2mm;color:#0984E3}.c{font-size:12pt;line-height:1.75;margin:0}.m{border:1.5px solid #C5CBD3;border-radius:4mm;padding:4mm 5mm;font-size:12pt;line-height:1.45}.f{margin-top:auto;font-size:9.5pt;line-height:1.45;color:#5B6670}'''
h=f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><link rel="stylesheet" href="marca/base.css"><style>{css}</style></head><body><div class="pg"><img src="marca/logos/mentor-logo-claro.svg" style="height:12mm;align-self:flex-start"><h1>Checklist do contrato digital</h1>
<h2>Antes de enviar</h2><p class="c">☐ O contrato diz o que será feito, o preço, as datas e o atraso<br>☐ O contrato diz que as partes aceitam a assinatura eletrônica<br>☐ Nome, CPF e e-mail de quem assina conferidos<br>☐ Cliente é empresa: quem assina tem poder para isso (contrato social ou procuração)<br>☐ Esse contrato não exige escritura ou cartório (confirme com o advogado)</p>
<h2>Frase para adaptar com o advogado</h2><div class="m">“As partes aceitam a assinatura eletrônica deste contrato, feita por [nome da plataforma], como meio válido de comprovar a autoria e a integridade do documento, nos termos do art. 10, § 2º, da MP 2.200-2/2001.”</div>
<h2>Na assinatura</h2><p class="c">☐ Enviado por provedor de assinatura eletrônica<br>☐ Todos assinaram, inclusive a minha empresa<br>☐ Data de cada assinatura conferida</p>
<h2>Depois</h2><p class="c">☐ PDF assinado baixado<br>☐ Registro de assinaturas baixado (data, hora e código de conferência)<br>☐ Os 2 arquivos na pasta do cliente, com cópia de segurança<br>☐ Vencimento e reajuste anotados na agenda</p>
<div class="f">Fontes: MP 2.200-2/2001, art. 10, §§ 1º e 2º; Código de Processo Civil, art. 784, III e § 4º (incluído pela Lei 14.620/2023). Material de apoio: não substitui a orientação do seu advogado. Mentor — Clareza para decidir.</div></div></body></html>'''
open('materiais/checklist-contrato-digital.html','w').write(h)
t=Path('.m-tmp.html');t.write_text(h)
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.goto('file://'+str(t.resolve()));g.pdf(path='materiais/checklist-contrato-digital.pdf',prefer_css_page_size=True,print_background=True);b.close()
t.unlink()
