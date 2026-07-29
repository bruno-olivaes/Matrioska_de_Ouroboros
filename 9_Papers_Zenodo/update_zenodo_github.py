import requests
import json
import time

ACCESS_TOKEN = 'nnVyC34QyevrEUsUtshEcwKG68x02DAi1U8e7ttpnyQIPAxCTtQYL1wbagd8'
HEADERS = {"Content-Type": "application/json"}
PARAMS = {'access_token': ACCESS_TOKEN, 'size': 100}
GITHUB_LINK = "https://github.com/bruno-olivaes/ouroboros-formal-proofs"

print("Buscando publicações no Zenodo...")
r = requests.get('https://zenodo.org/api/deposit/depositions', params=PARAMS)
deposits = r.json()

count = 0
for d in deposits:
    metadata = d.get('metadata', {})
    
    # Adicionando o link visivelmente no resumo (description)
    desc = metadata.get('description', '')
    if GITHUB_LINK not in desc:
        addition = f"<p><strong>Formal Verification & Source Code:</strong> The rigorous Lean 4 proofs and framework codebase are open-source and available at the <a href='{GITHUB_LINK}'>Ouroboros GitHub Repository</a>.</p>"
        metadata['description'] = desc + addition
            
    target_id = d['id']
    is_submitted = d['submitted']
    print(f"Atualizando: {metadata.get('title', '')[:50]}...")
    
    # Se já foi publicado, precisamos abrir um draft de edição primeiro
    if is_submitted:
        edit_r = requests.post(f"https://zenodo.org/api/deposit/depositions/{target_id}/actions/edit", params=PARAMS)
        if edit_r.status_code >= 300:
            print(f"  -> Falha ao abrir edição: {edit_r.text}")
            continue
        
    # Atualiza os metadados
    res = requests.put(f"https://zenodo.org/api/deposit/depositions/{target_id}", params=PARAMS, json={'metadata': metadata}, headers=HEADERS)
    
    if res.status_code < 300:
        print("  -> Sucesso!")
        count += 1
        # Publica novamente
        if is_submitted:
            pub_r = requests.post(f"https://zenodo.org/api/deposit/depositions/{target_id}/actions/publish", params=PARAMS)
            if pub_r.status_code >= 300:
                print(f"  -> Falha ao republicar: {pub_r.text}")
    else:
        print(f"  -> Falha ao atualizar: {res.text}")
        
    time.sleep(1) # Rate limit protection

print(f"\nFeito! {count} publicações atualizadas com o link do GitHub.")
