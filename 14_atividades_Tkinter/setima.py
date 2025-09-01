import tkinter as tk


janela = tk.Tk()
janela.title("=-=-=-Mudar a cor-=-=-=")
janela.geometry("400x300")


def mudar_para_vermelho():
    janela.configure(bg="red")

def mudar_para_verde():
    janela.configure(bg="green")

def mudar_para_azul():
    janela.configure(bg="blue")


botao_vermelho = tk.Button(janela, text="Vermelho", command=mudar_para_vermelho)
botao_vermelho.pack(pady=10)
botao_vermelho.configure(bg="red")

botao_verde = tk.Button(janela, text="Verde", command=mudar_para_verde)
botao_verde.pack(pady=10)
botao_verde.configure(bg="green")

botao_azul = tk.Button(janela, text="Azul", command=mudar_para_azul)
botao_azul.pack(pady=10)
botao_azul.configure(bg="blue")


janela.mainloop()