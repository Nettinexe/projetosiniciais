import tkinter as tk
import random
import string
import pyperclip

janela = tk.Tk()
janela.title("Gerador de senhas aleatórias")
janela.geometry("500x250")
janela.config(bg="#cccccc")

tk.Label(janela,text="Gerador de senhas",bg="#cccccc",fg="black",font=("Tahoma Bold",25)).pack(pady=5)
tk.Label(janela,text="Digite o tamanho de senha desejado",bg="#cccccc",fg="black",font=("Tahoma Bold",15)).pack(pady=5)
tamanhosenha = tk.Entry(janela,width=30).pack(pady=5)
button = tk.Button(janela, text="Gerar Senha", bg="#747474",font="Bold").pack(pady=5)
janela.mainloop()