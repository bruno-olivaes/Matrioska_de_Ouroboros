import requests
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

ACCESS_TOKEN = 'QEsWcPqNVuXNZJodMrjGH929kEut1sh15LvttKsEBogoWW2MW0gsVUn3sRth'
ORCID_ID = '0009-0003-5351-446X'
ZENODO_API_URL = 'https://zenodo.org/api/deposit/depositions'

headers = {"Content-Type": "application/json"}
params = {'access_token': ACCESS_TOKEN}

print("[Zenodo] Buscando todas as publicações...")
r = requests.get(ZENODO_API_URL, params={'access_token': ACCESS_TOKEN, 'size': 50})

if r.status_code != 200:
    print(f"Erro ao acessar API: {r.status_code}")
    sys.exit(1)

depositions = r.json()
print(f"Encontradas {len(depositions)} publicações/rascunhos.")

updated_count = 0

for dep in depositions:
    dep_id = dep['id']
    status = dep.get('state', 'unknown')
    submitted = dep.get('submitted', False)
    title = dep.get('title', 'Sem Título')
    
    metadata = dep.get('metadata', {})
    creators = metadata.get('creators', [])
    
    # Check if ORCID is already there
    needs_update = False
    for creator in creators:
        if 'orcid' not in creator:
            creator['orcid'] = ORCID_ID
            needs_update = True
            
    if not needs_update:
        print(f"[PULANDO] {dep_id} - ORCID já vinculado.")
        continue
        
    print(f"[PROCESSANDO] ID: {dep_id} - {title}")
    
    # 1. Se estiver publicado, precisamos destravar (edit)
    if submitted:
        print(f"  -> Destravando metadados (Edit)...")
        r_edit = requests.post(f"{ZENODO_API_URL}/{dep_id}/actions/edit", params=params)
        if r_edit.status_code not in [201, 200]:
            print(f"  -> Erro ao destravar: {r_edit.status_code} - {r_edit.text}")
            continue
            
    # 2. Atualizar metadados
    print(f"  -> Injetando ORCID...")
    data = {'metadata': metadata}
    r_put = requests.put(f"{ZENODO_API_URL}/{dep_id}", params=params, json=data, headers=headers)
    
    if r_put.status_code not in [200, 201]:
        print(f"  -> Erro ao atualizar: {r_put.status_code} - {r_put.text}")
        continue
        
    # 3. Se estava publicado, precisamos publicar novamente para selar a mudança
    if submitted:
        print(f"  -> Selando metadados (Publish)...")
        r_pub = requests.post(f"{ZENODO_API_URL}/{dep_id}/actions/publish", params=params)
        if r_pub.status_code not in [200, 202]:
            print(f"  -> Erro ao publicar: {r_pub.status_code} - {r_pub.text}")
            continue
            
    print(f"  -> [SUCESSO] ORCID vinculado ao artigo {dep_id}!")
    updated_count += 1

print(f"\n[FINALIZADO] Total de artigos atualizados com o seu ORCID: {updated_count}")
