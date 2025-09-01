import tkinter as tk

def atualizar_mensagem(mensagem):
    rotulo_mensagem.config(text=mensagem)


janela = tk.Tk()
janela.title("=-=-=-Saudações-=-=-=")
janela.geometry("300x200")


rotulo_mensagem = tk.Label(janela, text="Escolha uma saudação", font=("Arial", 14))
rotulo_mensagem.pack(pady=20)


botao_dia = tk.Button(janela, text="Bom dia", command=lambda: atualizar_mensagem("Bom dia!"))
botao_dia.pack(pady=5)

botao_tarde = tk.Button(janela, text="Boa tarde", command=lambda: atualizar_mensagem("Boa tarde!"))
botao_tarde.pack(pady=5)

botao_noite = tk.Button(janela, text="Boa noite", command=lambda: atualizar_mensagem("Boa noite!"))
botao_noite.pack(pady=5)


janela.mainloop()
