#ler e escrever
import json

def sistema_json():
    nome_arquivo = "dados_usuario.json"
    
    #dicionariozinho
    dados = {
        "nome": "João Silva",
        "idade": 30,
        "cidade": "Belo Horizonte",
        "hobbies": ["Futebol", "Leitura"]
    }
    
    try:
        # --- salvando e eescrevendo---
        print("Salvando dados no arquivo JSON...")
        with open(nome_arquivo, 'w', encoding='utf-8') as arquivo:
            # json.dump joga o dicionário para dentro do arquivo
            # ensure_ascii=False permite acentos, indent=4 deixa bonitinho
            json.dump(dados, arquivo, ensure_ascii=False, indent=4)
            
        print("ddados salvos com sucesso!\n")
        
        # --- Parte 2: Lendo de volta ---
        print("leendo dados do arquivo JSON...")
        with open(nome_arquivo, 'r', encoding='utf-8') as arquivo:
            dados_lidos = json.load(arquivo)
            
            print("--- dados recuperados ---")
            print(f"Nome: {dados_lidos['nome']}")
            print(f"Idade: {dados_lidos['idade']}")
            print(f"Cidade: {dados_lidos['cidade']}")
            
    except FileNotFoundError:
        print("Erro: O arquivo sumiu antes de conseguirmos ler.")
    except PermissionError:
        print("Erro de permissão ao acessar o arquivo.")
    except Exception as e:
        print(f"Ocorreu uma falha: {e}")

sistema_json()