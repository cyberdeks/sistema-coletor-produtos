from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import time

class Automacao:

    def __init__(self, login, senha):
        self.login = login
        self.senha = senha

    def executar(self):
        if self.login == "" or self.senha == "":
            raise ValueError("Login ou senha vazios.")
        
        options = Options()
        options.add_argument("--start-maximized")
        driver = webdriver.Chrome(options=options)
        driver.get("https://www.saucedemo.com/")

        time.sleep(3)

        driver.find_element(By.ID, "user-name").send_keys(self.login)
        driver.find_element(By.ID, "password").send_keys(self.senha)
        driver.find_element(By.ID, "login-button").click()

        time.sleep(2)

        produtos = driver.find_elements(By.CLASS_NAME, "inventory_item")

        lista_produtos = []

        for produto in produtos:
            nome = produto.find_element(By.CLASS_NAME, "inventory_item_name").text
            preco = produto.find_element(By.CLASS_NAME, "inventory_item_price").text

            lista_produtos.append((nome, preco))

        driver.quit()

        return lista_produtos
        