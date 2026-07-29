import requests

ACCESS_TOKEN = 'nnVyC34QyevrEUsUtshEcwKG68x02DAi1U8e7ttpnyQIPAxCTtQYL1wbagd8'
HEADERS = {"Content-Type": "application/json"}
PARAMS = {'access_token': ACCESS_TOKEN, 'size': 100}

print("Buscando todos os documentos (incluindo os já publicados)...")
r = requests.get('https://zenodo.org/api/deposit/depositions', params=PARAMS)
deposits = r.json()

pt_words = ["Sincronização", "Expansão", "Previsão", "Evidência", "Matrioska", "Período", "Forja", "Fronteiras", "Verificação"]

for d in deposits:
    if not d['submitted']:
        continue # Ignorar os rascunhos que já arrumamos no script anterior
        
    metadata = d.get('metadata', {})
    title = metadata.get('title', '')
    target_id = d['id']
    
    print(f"\nProcessando arquivo JÁ PUBLICADO: {title[:40]}...")
    
    lang = "por" if any(w in title for w in pt_words) else "eng"

    metadata['creators'] = [
        {"name": "Luçardo Olivaes, Bruno", "affiliation": "Matrioska de Ouroboros Research Program"}
    ]
    metadata['access_right'] = "open"
    metadata['license'] = "CC-BY-4.0"
    metadata['language'] = lang
    metadata['version'] = "1.0.0"
    
    # 1. Desbloquear para edição (cria um rascunho dos metadados)
    edit_r = requests.post(f"https://zenodo.org/api/deposit/depositions/{target_id}/actions/edit", params=PARAMS)
    if edit_r.status_code >= 300:
        print(f"  -> Falha ao desbloquear {target_id}:", edit_r.json())
        continue
        
    # 2. Enviar a atualização de metadados
    res = requests.put(f"https://zenodo.org/api/deposit/depositions/{target_id}", params=PARAMS, json={'metadata': metadata}, headers=HEADERS)
    if res.status_code < 300:
        print(f"  -> Metadados atualizados com sucesso!")
        
        # 3. Publicar as mudanças (salvar as edições do documento que já estava público)
        pub_r = requests.post(f"https://zenodo.org/api/deposit/depositions/{target_id}/actions/publish", params=PARAMS)
        if pub_r.status_code < 300:
            print(f"  -> Republicação finalizada. Direitos autorais garantidos!")
        else:
            print(f"  -> Falha ao republicar as mudanças:", pub_r.json())
    else:
        print(f"  -> Falha ao atualizar metadados:", res.json())

print("\nProcesso finalizado para os documentos publicados!")
