#leitor de csv
import csv

def ler_arquivo_usuario():
    nome_arquivo = input("Qual arquivo CSV você quer ler? (ex: pessoas.csv): ")
    
    try:
        with open(nome_arquivo, mode='r', encoding='utf-8') as arquivo:
            
            leitor = csv.reader(arquivo)
            
            print(f"\n--- Conteúdo de {nome_arquivo} ---")
            
            for linha in leitor:
                print(linha)
                
    except FileNotFoundError:
        print("Erro: Arquivo não encontrado. Verifique o nome digitado.")
    except Exception as e:
        print(f"Erro ao ler o arquivo: {e}")
        
ler_arquivo_usuario()