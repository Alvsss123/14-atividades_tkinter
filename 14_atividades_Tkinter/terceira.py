import tkinter as tk 


janela = tk.Tk()
janela.title("=-=-=-=-contador de cliques-=-=-=-=")
janela.geometry("400x300")

rotulo = tk.Label(janela, text="Clique no botao.")
rotulo.pack (pady=10)

def ao_clicar():
    rotulo.config(text="Botao clicado!")

botao = tk.Button(janela, text="Clique aqui!", command=ao_clicar)
botao.pack(pady=10)





janela.mainloop()
