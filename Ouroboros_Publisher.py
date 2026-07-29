import os
import requests
import json
import subprocess

# =====================================================================
# OUROBOROS PUBLISHER (SISTEMA DE ANCORAGEM CIENTÍFICA E OPEN-SOURCE)
# =====================================================================
# Instruções:
# 1. Cole suas chaves abaixo. NÃO COMITE ESTE ARQUIVO PÚBLICO!
# 2. Rode o script. Ele subirá o Preprint para o Zenodo e os códigos para o GitHub.

ZENODO_API_KEY = "QEsWcPqNVuXNZJodMrjGH929kEut1sh15LvttKsEBogoWW2MW0gsVUn3sRth"
GITHUB_TOKEN = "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"
GITHUB_REPO_URL = "https://github.com/SeuUsuario/SeuRepositorio.git"  # Troque pelo seu repo

ZENODO_URL = "https://zenodo.org/api/deposit/depositions"

def publish_to_zenodo():
    print("[>] INICIANDO ANCORAGEM NO ZENODO (BANCO DE DADOS SUÍÇO)...")
    headers = {"Content-Type": "application/json"}
    params = {'access_token': ZENODO_API_KEY}
    
    # 1. Criar Depósito Vazio
    data = {
        "metadata": {
            "title": "Abordagens de Sonificação Topológica em Aritmética Modular e Genômica",
            "upload_type": "preprint",
            "description": "Preprint sobre a intersecção de Teoria da Informação, Complexidade Genômica e Topologia Numérica via Aritmética Modular e Hashing Quaternário.",
            "creators": [{"name": "Pesquisador Ouroboros"}],
            "access_right": "open"
        }
    }
    
    try:
        r = requests.post(ZENODO_URL, params=params, json=data, headers=headers)
        if r.status_code == 201:
            deposition_id = r.json()['id']
            bucket_url = r.json()["links"]["bucket"]
            print(f"[-] Rascunho criado com sucesso! ID: {deposition_id}")
            
            # 2. Fazer Upload do Arquivo (Buscando da pasta de artefatos)
            # Como o arquivo pode estar na pasta brain/, o usuário precisará colocar o caminho correto, ou apenas copiar o arquivo pra mesa.
            filename = "Zenodo_Preprint_Draft.md" 
            if os.path.exists(filename):
                with open(filename, "rb") as fp:
                    r_file = requests.put(
                        f"{bucket_url}/{filename}",
                        data=fp,
                        params=params,
                    )
                if r_file.status_code == 201:
                    print(f"[+] Arquivo {filename} submetido ao Zenodo com sucesso!")
                else:
                    print("Erro ao subir arquivo:", r_file.text)
            else:
                print(f"[!] Erro: Arquivo {filename} não encontrado no diretório atual. Copie o arquivo para esta pasta.")
        else:
            print("Erro de autenticação no Zenodo. Verifique sua Chave API.")
            print(r.json())
    except Exception as e:
        print("[!] Erro na conexão com Zenodo:", e)

def publish_to_github():
    print("\n[>] INICIANDO PROPAGAÇÃO OPEN-SOURCE (GITHUB)...")
    try:
        # Se não for um repo git ainda, inicia um
        if not os.path.exists(".git"):
            subprocess.run(["git", "init"], check=True)
            subprocess.run(["git", "branch", "-M", "main"], check=True)
            
            auth_url = GITHUB_REPO_URL.replace("https://", f"https://oauth2:{GITHUB_TOKEN}@")
            subprocess.run(["git", "remote", "add", "origin", auth_url], check=True)
        
        print("[-] Adicionando arquivos (Scripts Python e README)...")
        subprocess.run(["git", "add", "*.py", "*.md"], check=True)
        subprocess.run(["git", "commit", "-m", "Ancoragem Inicial: Scripts Ouroboros Sanitizados"], check=True)
        
        print("[-] Empurrando para a Nuvem...")
        subprocess.run(["git", "push", "-u", "origin", "main"], check=True)
        print("[+] Códigos espelhados no GitHub com sucesso!")
    except subprocess.CalledProcessError:
        print("[!] Erro ao rodar comandos Git. Verifique se o Git está instalado e o Token está correto.")
    except Exception as e:
        print("[!] Erro fatal:", e)

if __name__ == "__main__":
    print("=========================================")
    print("   OUROBOROS SCIENTIFIC PUBLISHER V1")
    print("=========================================\n")
    
    if ZENODO_API_KEY != "SUA_CHAVE_DO_ZENODO_AQUI":
        publish_to_zenodo()
    else:
        print("[!] Pulo: Chave do Zenodo não configurada.")
        
    if GITHUB_TOKEN != "SEU_TOKEN_DO_GITHUB_AQUI":
        publish_to_github()
    else:
        print("[!] Pulo: Token do GitHub não configurado.")
    
    print("\n[>] Processo Finalizado.")
