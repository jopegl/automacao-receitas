import tkinter as tk
from tkinter import filedialog
from funcs import salvar_texto
import os

class App:
    def selecionar_pasta(self):
        self.pasta = filedialog.askdirectory()

    def __init__(self):
        self.janela = tk.Tk()
        self.janela.geometry('600x600')
        self.janela.title('Receita Médica')
        self.pasta = os.path.join(os.path.expanduser('~'), 'receitas-medicas-by-automacao-receitas')
        if not os.path.exists(self.pasta):
            os.makedirs(self.pasta)

        self.label = tk.Label(self.janela, text='Automação de Receitas', font=('Helvetica', 20))
        self.label.pack()

        self.label_nome = tk.Label(self.janela, text='Nome do paciente: ', font=('Helvetica', 10))
        self.label_nome.pack()

        self.caixa_nome = tk.Text(self.janela, width=60, height=1)
        self.caixa_nome.pack()

        self.label_texto = tk.Label(self.janela, text='Receita: ', font=('Helvetica', 10))
        self.label_texto.pack()

        self.caixa_receita = tk.Text(self.janela, width=60, height=20)
        self.caixa_receita.insert('1.0', 'USO EXTERNO \n')
        self.caixa_receita.pack()

        self.botao = tk.Button(self.janela, text='Salvar', command=lambda: salvar_texto(self.caixa_nome, self.caixa_receita, self.pasta))
        self.botao.pack()

        self.botao_pasta = tk.Button(self.janela, text='Selecionar pasta', command=self.selecionar_pasta)
        self.botao_pasta.pack()

        self.janela.mainloop()