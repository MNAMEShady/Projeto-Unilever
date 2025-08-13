from selenium import webdriver
from selenium.webdriver.common.by import By
import pandas as pd


df_full = pd.DataFrame()


def get_page_data():
    global df_full
    feedback_list = []
    response_list = []
    
    for titulo in range(1, 11):
        element = driver.find_element(By.XPATH, f"/html/body/div[1]/div[3]/div/div/main/section[2]/div[2]/div[2]/div[{titulo}]/a/h4")
        response = driver.find_element(By.XPATH, f"/html/body/div[1]/div[3]/div/div/main/section[2]/div[2]/div[2]/div[{titulo}]/div/span[1]")
        feedback_title = element.get_attribute("title")
        response_feedback = response.get_attribute("class")
        if response_feedback == "sc-1pe7b5t-4 cZrVnt":
            response_feedback = "Não Respondida"
        elif response_feedback == "sc-1pe7b5t-4 jKvVbt":
            response_feedback = "Resolvido"
        elif response_feedback == "sc-1pe7b5t-4 ihkTSQ":
            response_feedback = "Respondida"
        else:
            response_feedback = "Nada"
        feedback_list.append(feedback_title)
        response_list.append(response_feedback)

    df_provisory = pd.DataFrame({
        'Títulos': feedback_list,
        'Respostas': response_list
    })
    df_full = pd.concat([df_full, df_provisory], ignore_index=True)
    df_full.to_csv('Feedbacks_Unilever.csv', index=False, mode='a')
    return feedback_list, response_list

                    # Função headless do selenium, faz com que o scrapper rode em segundo plano.
                    # options = ChromeOptions()
                    # options.add_argument("--headless=new")
                    # ^^^^^^^^^^^^^^^ Tentativa fracassada!!!!!!!!!!!!!!!

driver = webdriver.Chrome()

driver.get("https://www.reclameaqui.com.br/empresa/unilever/lista-reclamacoes/?pagina=1&categoria=0000000000000045")
# Chamar a função
get_page_data()
driver.quit()

driver = webdriver.Chrome()

driver.get("https://www.reclameaqui.com.br/empresa/unilever/lista-reclamacoes/?pagina=2&categoria=0000000000000045")
# Chamar a função
get_page_data()
driver.quit()

driver = webdriver.Chrome()

driver.get("https://www.reclameaqui.com.br/empresa/unilever/lista-reclamacoes/?pagina=3&categoria=0000000000000045")
# Chamar a função
get_page_data()
driver.quit()
driver = webdriver.Chrome()

driver.get("https://www.reclameaqui.com.br/empresa/unilever/lista-reclamacoes/?pagina=4&categoria=0000000000000045")
# Chamar a função
get_page_data()
driver.quit()
driver = webdriver.Chrome()

driver.get("https://www.reclameaqui.com.br/empresa/unilever/lista-reclamacoes/?pagina=5&categoria=0000000000000045")
# Chamar a função
get_page_data()
driver.quit()
driver = webdriver.Chrome()

driver.get("https://www.reclameaqui.com.br/empresa/unilever/lista-reclamacoes/?pagina=6&categoria=0000000000000045")
# Chamar a função
get_page_data()
driver.quit()
driver = webdriver.Chrome()

driver.get("https://www.reclameaqui.com.br/empresa/unilever/lista-reclamacoes/?pagina=7&categoria=0000000000000045")
# Chamar a função
get_page_data()
driver.quit()
driver = webdriver.Chrome()

driver.get("https://www.reclameaqui.com.br/empresa/unilever/lista-reclamacoes/?pagina=8&categoria=0000000000000045")
# Chamar a função
get_page_data()
driver.quit()
driver = webdriver.Chrome()

driver.get("https://www.reclameaqui.com.br/empresa/unilever/lista-reclamacoes/?pagina=9&categoria=0000000000000045")
# Chamar a função
get_page_data()
driver.quit()
driver = webdriver.Chrome()

driver.get("https://www.reclameaqui.com.br/empresa/unilever/lista-reclamacoes/?pagina=10&categoria=0000000000000045")
# Chamar a função
get_page_data()
driver.quit()