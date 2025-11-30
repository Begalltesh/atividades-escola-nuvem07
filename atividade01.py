#analise com pandas
import pandas as pd
import os

if not os.path.exists('logs_treino.csv'):
    dados_teste = {
        'id': [1, 2, 3, 4, 5],
        'tempo_execucao': [12.5, 15.2, 10.0, 14.8, 11.5],
        'status': ['ok', 'ok', 'erro', 'ok', 'ok']
    }
    df_teste = pd.DataFrame(dados_teste)
    df_teste.to_csv('logs_treino.csv', index=False)
    print("Aviso: Criei um arquivo 'logs_treino.csv' para você testar.\n")
# ----------------------------------------------------------

def analisar_logs():
    nome_arquivo = "logs_treino.csv"
    
    try:
        print(f"lendo o arquivo '{nome_arquivo}'...")
        
        #o pandas vai ler o CSV e transformar em uma tabela 
        tabela = pd.read_csv(nome_arquivo)
        
        media = tabela['tempo_execucao'].mean()
        desvio = tabela['tempo_execucao'].std()
        
        print("\n--- Estatísticas de Tempo de Execução ---")
        print(f"Média: {media:.2f} segundos")
        print(f"Desvio Padrão: {desvio:.2f}")
        
    except FileNotFoundError:
        print("Erro: O arquivo não foi encontrado.")
    except KeyError:
        print("Erro: A coluna 'tempo_execucao' não existe no arquivo.")
    except Exception as e:
        print(f"Erro inesperado: {e}")

analisar_logs()