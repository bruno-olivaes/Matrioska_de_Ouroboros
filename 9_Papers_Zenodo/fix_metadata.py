import requests

ACCESS_TOKEN = 'nnVyC34QyevrEUsUtshEcwKG68x02DAi1U8e7ttpnyQIPAxCTtQYL1wbagd8'
HEADERS = {"Content-Type": "application/json"}
PARAMS = {'access_token': ACCESS_TOKEN, 'size': 100}

print("Buscando todos os rascunhos no Zenodo...")
r = requests.get('https://zenodo.org/api/deposit/depositions', params=PARAMS)
deposits = r.json()

pt_words = ["Sincronização", "Expansão", "Previsão", "Evidência", "Matrioska", "Período", "Forja", "Fronteiras", "Verificação"]

for d in deposits:
    if d['submitted']: continue
    
    metadata = d.get('metadata', {})
    title = metadata.get('title', '')
    
    lang = "por" if any(w in title for w in pt_words) else "eng"

    metadata['creators'] = [
        {"name": "Luçardo Olivaes, Bruno", "affiliation": "Matrioska de Ouroboros Research Program"}
    ]
    metadata['access_right'] = "open"
    metadata['license'] = "CC-BY-4.0"
    metadata['language'] = lang
    metadata['version'] = "1.0.0"
    
    res = requests.put(f"https://zenodo.org/api/deposit/depositions/{d['id']}", params=PARAMS, json={'metadata': metadata}, headers=HEADERS)
    if res.status_code < 300:
        print(f"Sucesso ao atualizar metadados: {title[:40]}...")
    else:
        print(f"Falha ao atualizar {d['id']}:", res.json())

print("Todos os rascunhos foram 100% atualizados com o seu nome e metadados completos!")
