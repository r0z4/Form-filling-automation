import datetime
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options

URL_FORM = "https://forms.office.com/pages/responsepage.aspx?id=BYI45EuVbUqheE_EO6cQAomK4tJNdMRHmMCUsflDElZUNFFDR1FDNTBaNzM1SkM0VEYxWEtKMzgwUS4u"
RELATORIO = "relatorio.txt"
DRIVER_PATH = r"C:\Automacoes\msedgedriver.exe"
USER_DATA_PATH = r"C:\Users\senac\AppData\Local\Microsoft\Edge\User Data"
PROFILE_NAME = "Profile 1"

def registrar_status(mensagem):
    with open(RELATORIO, "a", encoding="utf-8") as f:
        agora = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        f.write(f"{agora} - {mensagem}\n")

def try_click(driver, wait, selectors, desc=""):
    for by, value in selectors:
        try:
            elem = wait.until(EC.presence_of_element_located((by, value)))
            elem.click()
            print(f">> Clicou '{desc}' com seletor: {by=} {value}")
            return True
        except Exception:
            continue
    print(f">> Não conseguiu clicar: {desc}")
    return False

def click_opcao_sor(driver, wait):
    sor_selectors = [
        (By.XPATH, "//*[contains(text(),'SOR')]"),
        (By.XPATH, "//div[contains(@aria-label, 'SOR')]"),
        (By.XPATH, "//div[@role='option' and contains(text(),'SOR')]"),
        (By.XPATH, "//div[contains(@class, 'option')]//*[contains(text(),'SOR')]"),
        (By.XPATH, "//span[contains(text(),'SOR')]"),
        (By.XPATH, "//li[contains(text(),'SOR')]"),
    ]
    return try_click(driver, wait, sor_selectors, "opção SOR")

def preencher_formulario():
    driver = None
    try:
        print(">> Abrindo Edge com perfil personalizado...")
        edge_options = Options()
        edge_options.add_argument(f"--user-data-dir={USER_DATA_PATH}")
        edge_options.add_argument(f"--profile-directory={PROFILE_NAME}")

        service = Service(DRIVER_PATH)
        driver = webdriver.Edge(service=service, options=edge_options)
        driver.get(URL_FORM)
        wait = WebDriverWait(driver, 7)

        try_click(driver, wait, [
            (By.ID, "r9778d700432740a9b6bb841ab0be742c_placeholder_content"),
            (By.XPATH, "//*[@id='r9778d700432740a9b6bb841ab0be742c_placeholder_content']"),
            (By.XPATH, "//div[text()='Selecionar sua']")
        ], "caixa unidade")

        click_opcao_sor(driver, wait)

        # Seleciona encerramento de expediente
        try_click(driver, wait, [
            (By.XPATH, "//input[@type='radio' and @value='Encerramento de expediente da Unidade']"),
            (By.XPATH, "//*[contains(@aria-label,'Encerramento de expediente') and @type='radio']"),
            (By.CSS_SELECTOR, "input[type='radio'][value*='Encerramento de expediente']"),
            (By.XPATH, "//*[@id='question-list']/div[2]//input[contains(@value,'Encerramento de expediente')]")
        ], "Período encerramento expediente")

        perguntas = [
            ("3", [(By.XPATH, "//*[@id='question-list']/div[3]/div[2]/div/div[1]/div[1]/div/label/span[1]/input")]),
            ("4", [(By.XPATH, "//*[@id='question-list']/div[4]/div[2]/div/div[1]/div[1]/div/label/span[1]/input")]),
            ("5", [(By.XPATH, "//*[@id='question-list']/div[5]/div[2]/div/div[1]/div[3]/div/label/span[1]/input")]),
            ("6", [(By.XPATH, "//*[@id='question-list']/div[6]/div[2]/div/div[1]/div[1]/div/label/span[1]/input")]),
            ("7", [(By.XPATH, "//*[@id='question-list']/div[7]/div[2]/div/div[1]/div[3]/div/label/span[1]/input")]),
            ("8", [(By.XPATH, "//*[@id='question-list']/div[8]/div[2]/div/div[1]/div[3]/div/label/span[1]/input")]),
            ("9", [(By.XPATH, "//*[@id='question-list']/div[9]/div[2]/div/div[1]/div[1]/div/label/span[1]/input")]),
            ("10", [(By.XPATH, "//*[@id='question-list']/div[10]/div[2]/div/div[1]/div[1]/div/label/span[1]/input")]),
            ("11", [(By.XPATH, "//*[@id='question-list']/div[11]/div[2]/div/div[1]/div[3]/div/label/span[1]/input")]),
            ("12", [(By.XPATH, "//*[@id='question-list']/div[12]/div[2]/div/div[1]/div[1]/div/label/span[1]/input")]),
            ("13", [(By.XPATH, "//*[@id='question-list']/div[13]/div[2]/div/div[1]/div[1]/div/label/span[1]/input")]),
            ("14", [(By.XPATH, "//*[@id='question-list']/div[14]/div[2]/div/div[1]/div[3]/div/label/span[1]/input")]),
            ("15", [(By.XPATH, "//*[@id='question-list']/div[15]/div[2]/div/div[1]/div[1]/div/label/span[1]/input")]),
            ("16", [(By.XPATH, "//*[@id='question-list']/div[16]/div[2]/div/div[1]/div[1]/div/label/span[1]/input")]),
            ("17", [(By.XPATH, "//*[@id='question-list']/div[17]/div[2]/div/div[1]/div[3]/div/label/span[1]/input")]),
            ("18", [(By.XPATH, "//*[@id='question-list']/div[18]/div[2]/div/div[1]/div[1]/div/label/span[1]/input")]),
            ("19", [(By.XPATH, "//*[@id='question-list']/div[19]/div[2]/div/div[1]/div[1]/div/label/span[1]/input")]),
            ("20", [(By.XPATH, "//*[@id='question-list']/div[20]/div[2]/div/div[1]/div[1]/div/label/span[1]/input")]),
            ("21", [(By.XPATH, "//*[@id='question-list']/div[21]/div[2]/div/div[1]/div[3]/div/label/span[1]/input")]),
        ]
        for desc, sels in perguntas:
            try_click(driver, wait, sels, f"Pergunta {desc}")

        try_click(driver, wait, [
            (By.XPATH, "//*[@id='question-list']/div[22]/div[2]/div/div[1]/div[2]/div/label/span[1]/input"),
        ], "Estoque Não")

        try_click(driver, wait, [
            (By.XPATH, "//*[@id='form-main-content1']/div/div/div[2]/div[3]/div/button"),
            (By.XPATH, "//button[contains(text(), 'Enviar')]"),
        ], "Botão Enviar")

        time.sleep(2)
        print(">> SUCESSO: Formulário enviado com sucesso!")
        registrar_status("SUCESSO - Formulário enviado com sucesso!")
    except Exception as e:
        print(f">> ERRO: {repr(e)}")
        registrar_status(f"ERRO - {repr(e)}")
        if driver:
            driver.quit()
        raise
    if driver:
        driver.quit()

if __name__ == "__main__":
    preencher_formulario()
