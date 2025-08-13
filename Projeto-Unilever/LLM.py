import pandas as pd
import google.generativeai as genai
import time
import json
from creds import API_KEY


df = pd.read_csv('Feedbacks_Unilever_processado.csv')


genai.configure(api_key=API_KEY)

# Inicializar o modelo Gemini
model = genai.GenerativeModel('gemini-pro')


def analyze_with_llm(titulo_limpo):
    """
    Função que envia o título para o LLM e retorna o sentimento e o motivo.
    """
    # Prompt de avaliação de 'sentimento'.
    prompt_text = (
        f"Analise a seguinte reclamação sobre um desodorante. "
        f"Classifique o sentimento como 'Positivo', 'Negativo' ou 'Neutro'. "
        f"Em seguida, identifique o problema principal em no máximo 5 palavras. "
        f"Formate a resposta como um JSON válido com as chaves 'sentimento' e 'problema'. "
        f"Reclamação: '{titulo_limpo}'"
    )

    try:
        response = model.generate_content(prompt_text)
        result_content = response.text.strip().replace("```json", "").replace("```", "").strip()
        result_json = json.loads(result_content)
        
        return result_json.get('sentimento'), result_json.get('problema')
        
    except Exception as e:
        print(f"Erro na requisição à API: {e}")
        return 'Erro', 'Erro'
# Seta dois novos dataframes
df['sentimento'] = None
df['problema'] = None

for index, row in df.iterrows():
    if pd.isna(row['Títulos_limpo']) or row['Títulos_limpo'] == '':
        continue
    
    print(f"Analisando: '{row['Títulos_limpo']}'")
    sentimento, problema = analyze_with_llm(row['Títulos_limpo'])
    
    df.loc[index, 'sentimento'] = sentimento
    df.loc[index, 'problema'] = problema
    
    time.sleep(1) 

df.to_csv('Feedbacks_Unilever_analisado.csv', index=False)