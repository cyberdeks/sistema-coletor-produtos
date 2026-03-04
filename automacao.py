import time

class Automacao:

    def __init__(self, login, senha):
        self.login = login
        self.senha = senha

    def executar(self):
            print("Iniciando automação...")
            time.sleep(2)
            
            if self.login == "" or self.senha == "":
                raise ValueError("Login ou senha vazios")
            
            time.sleep(1)

            return "Automação executada com sucesso!"
        
        