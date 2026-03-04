import tkinter as tk
from automacao import Automacao
from excel import salvar_em_excel


class App:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Sistema Coletor Web")
        self.root.geometry("400x250")
        self.root.resizable(False, False)

        self.criar_widgets()
    
    def criar_widgets(self):
        tk.Label(self.root, text="Login:").pack(pady=5)
        self.entry_login = tk.Entry(self.root)
        self.entry_login.pack()

        tk.Label(self.root, text="Senha:").pack(pady=5)
        self.entry_senha = tk.Entry(self.root, show="*")
        self.entry_senha.pack()

        # Guardar o botão dentro do objeto
        self.botao_executar = tk.Button(self.root, text="Executar", command=self.executar)
        self.botao_executar.pack(pady=20)

        self.label_resultado = tk.Label(self.root, text="")
        self.label_resultado.pack(pady=10)

    def executar(self):

        login = self.entry_login.get()
        senha = self.entry_senha.get()

        self.botao_executar.config(state="disabled")
        self.label_resultado.config(text="Executando")

        try:
            automacao = Automacao(login, senha)
            resultado = automacao.executar()
            
            salvar_em_excel(resultado)

            self.label_resultado.config(text=f"{len(resultado)} produtos coletados e salvos em Excel.")

        except Exception as erro:
            self.label_resultado.config(text=f"Erro: {erro}")

        # Mesmo que dê erro, o finally executa
        finally:
            self.botao_executar.config(state="normal")

    def iniciar(self):
        self.root.mainloop()

