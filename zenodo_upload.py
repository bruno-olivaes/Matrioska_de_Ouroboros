import requests
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

ACCESS_TOKEN = 'QEsWcPqNVuXNZJodMrjGH929kEut1sh15LvttKsEBogoWW2MW0gsVUn3sRth'
# Para produção no Zenodo, a URL é zenodo.org. (sandbox.zenodo.org é para testes, mas vamos direto pro draft no oficial)
ZENODO_API_URL = 'https://zenodo.org/api/deposit/depositions'

headers = {"Content-Type": "application/json"}
params = {'access_token': ACCESS_TOKEN}

print("[Zenodo] Criando Rascunho (Draft) do Depósito...")
r = requests.post(ZENODO_API_URL,
                  params=params,
                  json={},
                  headers=headers)

if r.status_code not in [201, 200]:
    print(f"Erro ao criar depósito: {r.status_code} - {r.text}")
    sys.exit(1)

deposition_id = r.json()['id']
bucket_url = r.json()['links']['bucket']

print(f"[Zenodo] Depósito criado! ID: {deposition_id}")

# 2. Subir os Arquivos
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
        print(f"[AVISO] Arquivo {arquivo} não encontrado localmente. Pulando.")
        continue
    
    print(f"[Zenodo] Fazendo upload de {arquivo}...")
    with open(arquivo, "rb") as fp:
        nome_arquivo_limpo = arquivo.split('/')[-1]
        r = requests.put(
            f"{bucket_url}/{nome_arquivo_limpo}",
            data=fp,
            params=params,
        )
    if r.status_code == 200 or r.status_code == 201:
        print(f"  -> Upload de {arquivo} concluído!")
    else:
        print(f"  -> Erro no upload de {arquivo}: {r.status_code} - {r.text}")

# 3. Adicionar Metadados
data = {
    'metadata': {
        'title': 'The Ouroboros Isomorphism: Topological Sonification of Prime Numbers, DNA Base-4 Hashing, and Life as an Entropy Engine in Emergent Gravity (v2.0)',
        'upload_type': 'publication',
        'publication_type': 'workingpaper',
        'description': 'A novel theoretical framework bridging computational number theory, genomics, and cosmological thermodynamics. Formulates the Modulo-9 Vacuum Geometry, Base-4 DNA Hashing, and Chaos Engine Biological Isomorphism. This v2.0 includes computational proofs for Navier-Stokes zero-drag, Orch-OR Kuramoto thermal immunity, and PDB crystallographic topological constraints.',
        'creators': [{'name': 'Luçardo Olivaes, Bruno', 'affiliation': 'Ouroboros Deep Tech Research Program'}],
        'keywords': ['Emergent Gravity', 'Quantum Vacuum', 'Modulo-9', 'Thermodynamics', 'Biophysics', 'DNA Hashing']
    }
}

print("[Zenodo] Atualizando Metadados...")
r = requests.put(f"{ZENODO_API_URL}/{deposition_id}",
                 params=params, data=json.dumps(data),
                 headers=headers)

if r.status_code == 200:
    print("[Zenodo] Metadados atualizados com sucesso!")
    print("\n=======================================================")
    print("🚀 SUCESSO! O Rascunho está pronto no Zenodo.")
    print("Acesse sua conta em https://zenodo.org/deposit")
    print(f"Procure pelo depósito ID: {deposition_id}")
    print("Revise e clique em 'Publish' manualmente para gerar o DOI!")
    print("=======================================================")
else:
    print(f"Erro nos metadados: {r.status_code} - {r.text}")
