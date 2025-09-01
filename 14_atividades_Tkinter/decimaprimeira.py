import tkinter as tk

def iniciar_contagem():
    contador = 10
    atualizar_contador(contador)

def atualizar_contador(valor):
    if valor >= 0:
        rotulo_contador.config(text=str(valor))
        janela.after(1000, lambda: atualizar_contador(valor - 1))


janela = tk.Tk()
janela.title("=-=-=-Contador Regressivo-=-=-=")
janela.geometry("300x250")
janela.configure(bg="silver")


rotulo_contador = tk.Label(janela, text="", font=("Arial", 24))
rotulo_contador.pack(pady=30)
rotulo_contador.configure(bg="silver")



botao_iniciar = tk.Button(janela, text="Iniciar Contagem", command=iniciar_contagem)
botao_iniciar.pack()
botao_iniciar.configure(bg="light blue")


janela.mainloop()