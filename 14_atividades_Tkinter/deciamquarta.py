import tkinter as tk


def sair():
    janela.destroy()


janela = tk.Tk()
janela.title("=-=-=-=-Botão de Sair-=-=-=-=")


botao_sair = tk.Button(janela, text="Sair", command=sair, font=("Arial", 14))
botao_sair.pack(pady=20)


janela.mainloop()