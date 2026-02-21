# python -m venv myvenv
#.\venv\Scripts\activate
# pip install selenium webdriver-manager python-dotenv

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import os
import time
from dotenv import load_dotenv


def abrir_linkedin_limpo():

    usuario = os.getenv("LINKEDIN_USER2")
    senha = os.getenv("LINKEDIN_PASSWORD2")
    #LINKEDIN_USER=nome do meu usuario
    #LINKEDIN_PASSWORD=asmdfasfsafdsa
    #print(usuario)
    #print(senha)


    # 1. Configurações básicas (Opcional: manter janela aberta)
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized") # Iniciar maximizado

    # 2. Inicializa o Driver baixando automaticamente a versão correta do Chrome
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)

    # 3. Abre a página do LinkedIn
    driver.get("https://www.linkedin.com")
    print("LinkedIn aberto em uma sessão limpa!")

    # Aguarda 10 segundos para você visualizar a página
    time.sleep(1)

#find_element(onde olhar, o que olhar)
 
    botao_entrar = driver.find_element(By.XPATH, "//a[contains(text(), 'Entrar')]")
    botao_entrar.click()

    campo_usuario = driver.find_element(By.ID, "username")
    campo_usuario.send_keys(usuario)

    campo_senha = driver.find_element(By.ID, "password")
    campo_senha.send_keys(senha)

    botao_submit = driver.find_element(By.XPATH, "//button[@type='submit']")
    botao_submit.click()

    input("Pressione Enter para fechar o navegador...")




if __name__ == "__main__":
    abrir_linkedin_limpo()