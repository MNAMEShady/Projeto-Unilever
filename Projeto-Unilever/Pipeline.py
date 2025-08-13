import pandas as pd
import re

# Carregar o arquivo CSV
df = pd.read_csv('Feedbacks_Unilever.csv')

# Função para pré-processar o texto de forma segura e com acentos
def preprocess_text(text):
    """
    Função para limpar o texto de um título, preservando letras acentuadas.
    """
    if isinstance(text, str):
        # Converte tudo para minúsculas
        text = text.lower()
        
        # Expressão regular ajustada:
        # Permite letras de 'a' a 'z', números, espaços e as letras acentuadas comuns em português.
        text = re.sub(r'[^a-z0-9áéíóúãõâêîôûç\s]', '', text)
        
        # Remove espaços extras
        text = re.sub(r'\s+', ' ', text).strip()
        
    return text

# Aplicar a função de pré-processamento na coluna 'Títulos'
df['Títulos_limpo'] = df['Títulos'].apply(preprocess_text)

# Salvar os dados em um novo arquivo CSV
df.to_csv('Feedbacks_Unilever_processado.csv', index=False)