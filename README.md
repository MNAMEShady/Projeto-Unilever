           Projeto-Unilever

  A ideia do projeto em sí é uma básica análise de dados com: coleta automática via scrapper; Montagem de um arquivo csv e pipeline dos dados; E análise via LLM (Google - Gemini) que não foi possível ser executada por falta de assinatura da API, mas o código está escrito de acordo com a documentação no site. Então apenas alguns ajustes + a licença e o código vai rodar tranquilamente. 
  Lembrando que é uma análise superficial de uma base de dados que montei do site ReclameAqui, por ser um site famoso em feedbacks de clientes.
  Utilização da linguagem de python com as bibliotecas selenium, pandas e google.generativeai.

  O primeiro arquivo a ser executado é o DataScrap.py para fazer a coleta de dados, vai gerar um csv 'Feedbacks_Unilever.csv;
  Segundo passo é executar o arquivo Pipeline.py, para modelagem dos dados e gerar o 'Feedbacks_Unilever_processado.csv';
  Depois seria executar o arquivo LLM.py para análise da IA e ele retornaria um arquivo formatado com os 'sentimentos' dos feedbacks dos clientes, assim com a base de dados processada e analisada pela IA, seria possível desenvolver dashboards ou qualquer ferramenta necessária para prosseguir com as informações coletadas.
