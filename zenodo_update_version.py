import requests
import json
import sys
import os

sys.stdout.reconfigure(encoding='utf-8')

ACCESS_TOKEN = 'QEsWcPqNVuXNZJodMrjGH929kEut1sh15LvttKsEBogoWW2MW0gsVUn3sRth'
ZENODO_API_URL = 'https://zenodo.org/api/deposit/depositions'
params = {'access_token': ACCESS_TOKEN, 'size': 100}

print("[Zenodo] Buscando suas publicações existentes...")
r = requests.get(ZENODO_API_URL, params=params)

if r.status_code != 200:
    print(f"Erro ao buscar publicações: {r.status_code} - {r.text}")
    sys.exit(1)

depositions = r.json()
target_title = 'O Isomorfismo Ouroboros: Sonificação Topológica de Números Primos, Hashing de Base 4 de DNA e a Vida como Motor de Entropia na Gravidade Emergente'

original_id = None
for dep in depositions:
    if dep.get('title') == target_title and dep.get('state') == 'done':
        original_id = dep.get('id')
        print(f"[Zenodo] Encontrada publicação original (ID: {original_id})!")
        break

if not original_id:
    print("[Aviso] Não encontrei uma publicação já concluída ('done') com esse exato título.")
    print("Vamos listar os IDs que você tem para você confirmar:")
    for dep in depositions:
        print(f" - ID: {dep.get('id')} | Status: {dep.get('state')} | Título: {dep.get('title')}")
    sys.exit(1)

# 2. Criar Nova Versão
print(f"[Zenodo] Solicitando criação de Nova Versão (V2) para o ID {original_id}...")
new_version_url = f"{ZENODO_API_URL}/{original_id}/actions/newversion"
r_new = requests.post(new_version_url, params=params)

if r_new.status_code != 201:
    print(f"Erro ao criar nova versão: {r_new.status_code} - {r_new.text}")
    sys.exit(1)

new_draft_url = r_new.json()['links']['latest_draft']
new_draft_id = new_draft_url.split('/')[-1]

print(f"[Zenodo] Nova versão rascunho criada! Novo ID: {new_draft_id}")

# 3. Buscar os links do novo rascunho para fazer upload
r_draft = requests.get(new_draft_url, params=params)
bucket_url = r_draft.json()['links']['bucket']

# 4. Fazer upload dos arquivos novos (em markdown e imagens)
arquivos_para_subir = [
    "Zenodo_Paper_Ouroboros.pdf",
    "Zenodo_Paper_Ouroboros_PTBR.pdf",
    "resultado_cosmologia_fluida.png",
    "10_Pesquisa_Aplicada_DeepTech/cfd_ouroboros_heatmap.png",
    "10_Pesquisa_Aplicada_DeepTech/kuramoto_microtubule_plot.png",
    "10_Pesquisa_Aplicada_DeepTech/ouroboros_cfd_lbm.py",
    "10_Pesquisa_Aplicada_DeepTech/microtubule_kuramoto_test.py",
    "10_Pesquisa_Aplicada_DeepTech/microtubule_pdb_scanner.py"
]

for arquivo in arquivos_para_subir:
    if not os.path.exists(arquivo):
        print(f"[AVISO] Arquivo {arquivo} não encontrado localmente.")
        continue
    
    print(f"[Zenodo] Fazendo upload de {arquivo}...")
    with open(arquivo, "rb") as fp:
        r_up = requests.put(
            f"{bucket_url}/{arquivo.split('/')[-1]}", # upload só com o nome base do arquivo
            data=fp,
            params=params,
        )
    if r_up.status_code in [200, 201]:
        print(f"  -> Upload concluído!")
    else:
        print(f"  -> Erro no upload: {r_up.status_code} - {r_up.text}")

print("\n=======================================================")
print(f"🚀 SUCESSO! A NOVA VERSÃO (Update) foi gerada no Zenodo.")
print(f"Acesse: https://zenodo.org/deposit/{new_draft_id}")
print("=======================================================")
