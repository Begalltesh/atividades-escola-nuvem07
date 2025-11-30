#programa que cria arquivo (por falta de nome melhor...)
import csv

def criar_tabela_pessoas():
    #dados ficticios
    dados_pessoas = [
        ["Nome", "Idade", "Cidade"],
        ["PaulinhoBR", 22, "São Paulo"],
        ["Criatura", 50, "Rio de Janeiro"],
        ["igor", 24, "Salvador"]
    ]
    
    nome_arquivo = input("Digite o nome do arquivo para salvar (ex: pessoas.csv): ")
    
    if not nome_arquivo.endswith('.csv'):
        nome_arquivo += '.csv'
        
    try:
        with open(nome_arquivo, mode='w', newline='', encoding='utf-8') as arquivo:
            
            #cria o csv
            escritor = csv.writer(arquivo)
            
            escritor.writerows(dados_pessoas)
            
        print(f"\nSucesso! Arquivo '{nome_arquivo}' criado com sucesso.")
        
    except PermissionError:
        print("Erro: Sem permissão para salvar. Verifique se o arquivo já está aberto.")
    except Exception as e:
        print(f"Falha ao salvar o arquivo: {e}")

criar_tabela_pessoas()