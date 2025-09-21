from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
import tkinter as tk
import os

def formar_arquivo(nome, texto, caminho):
    nome_base = nome.strip()
    arquivo_pdf = os.path.join(caminho, f'{nome}.pdf')
    contador = 1
    while os.path.exists(arquivo_pdf):
        arquivo_pdf = os.path.join(caminho, f'{nome_base} ({contador}).pdf')
        contador+=1
    c = canvas.Canvas(arquivo_pdf, pagesize = A4)
    c.drawImage('fundo.png',0,0, width=A4[0], height=A4[1])
    n = c.beginText(100, 700)
    n.setFont('Helvetica', 12)
    n.textLine(nome.strip())
    c.drawText(n)
    t = c.beginText(100, 650)
    t.setFont('Helvetica', 12)
    for linha in texto.splitlines():
        linha = linha.replace('\t','       ')
        t.textLine(linha)
    c.drawText(t)
    c.save()
    os.startfile(arquivo_pdf)

def salvar_texto(caixa_nome, caixa_texto, caminho):
    nome = 'teste'
    nome = caixa_nome.get('1.0', tk.END).strip()
    texto = 'teste'
    texto = caixa_texto.get('1.0', tk.END)
    formar_arquivo(nome = nome, texto = texto, caminho=caminho)



