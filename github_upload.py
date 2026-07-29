import requests
import subprocess
import sys
import os

TOKEN = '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'
USERNAME = 'bruno-olivaes'
REPO_NAME = 'Matrioska_de_Ouroboros'

# 1. Criar repositório no GitHub via API
headers = {
    'Authorization': f'token {TOKEN}',
    'Accept': 'application/vnd.github.v3+json'
}

data = {
    'name': REPO_NAME,
    'description': 'The Ouroboros Framework: Computational Scripts for Vacuum Geometry and DNA Thermodynamic Hashing',
    'private': False
}

print(f"[GitHub] Verificando/Criando Repositório '{REPO_NAME}'...")
r = requests.post('https://api.github.com/user/repos', headers=headers, json=data)
if r.status_code == 201:
    print(f"[GitHub] Repositório '{REPO_NAME}' criado com sucesso!")
elif r.status_code == 422: # Unprocessable Entity (usually means it already exists)
    print(f"[GitHub] O repositório '{REPO_NAME}' já existe. Prosseguindo...")
else:
    print(f"[Erro] Falha ao criar repo: {r.status_code} - {r.text}")

# 2. Configurar o Git local e Push
REMOTE_URL = f"https://{USERNAME}:{TOKEN}@github.com/{USERNAME}/{REPO_NAME}.git"

def run_cmd(cmd):
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"[Erro Git] {cmd}\n{result.stderr}")
    return result.returncode == 0

print("[Git] Inicializando repositório local...")
if not os.path.exists(".git"):
    run_cmd("git init")

print("[Git] Configurando origin...")
# Remove origin se existir para atualizar com o token novo
subprocess.run("git remote remove origin", shell=True, capture_output=True)
run_cmd(f"git remote add origin {REMOTE_URL}")

# Puxa a branch principal como main
run_cmd("git branch -M main")

print("[Git] Adicionando arquivos (Scripts, READMEs e Imagens)...")
arquivos_add = [
    "GitHub_README_Ouroboros_PTBR.md",
    "GitHub_README_Ouroboros.md",
    "Ouroboros_Prime_Acoustics.py",
    "Ouroboros_DNA_Scanner.py",
    "Ouroboros_Fluid_Cosmology.py",
    "resultado_cosmologia_fluida.png",
    "prime_mandala.png",
    "10_Pesquisa_Aplicada_DeepTech/cfd_ouroboros_heatmap.png",
    "10_Pesquisa_Aplicada_DeepTech/kuramoto_microtubule_plot.png",
    "10_Pesquisa_Aplicada_DeepTech/ouroboros_cfd_lbm.py",
    "10_Pesquisa_Aplicada_DeepTech/microtubule_kuramoto_test.py",
    "10_Pesquisa_Aplicada_DeepTech/microtubule_pdb_scanner.py",
    "Zenodo_Paper_Ouroboros.md",
    "Zenodo_Paper_Ouroboros_PTBR.md"
]

for arq in arquivos_add:
    if os.path.exists(arq):
        run_cmd(f"git add {arq}")

# Commit e Push
print("[Git] Fazendo o Commit...")
run_cmd('git commit -m "Publicação Oficial do Ouroboros Framework v1.0"')

print("[Git] Empurrando (Push) para o GitHub (Isso pode demorar alguns segundos)...")
sucesso = run_cmd("git push -u origin main --force")

if sucesso:
    print("\n=======================================================")
    print("🚀 SUCESSO ABSOLUTO! Código publicado no GitHub.")
    print(f"O seu repositório está vivo em: https://github.com/{USERNAME}/{REPO_NAME}")
    print("=======================================================")
else:
    print("\n[AVISO] Houve um problema no Push. Verifique a chave de API ou a conexão.")
