import tkinter as tk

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

        tk.Button(self.root, text="Executar", command=self.executar).pack(pady=20)

    def executar(self):
        print("Botão clicado!")

    def iniciar(self):
        self.root.mainloop()

