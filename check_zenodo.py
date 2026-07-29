import requests
import json

ACCESS_TOKEN = 'QEsWcPqNVuXNZJodMrjGH929kEut1sh15LvttKsEBogoWW2MW0gsVUn3sRth'
ZENODO_API_URL = 'https://zenodo.org/api/deposit/depositions'

params = {'access_token': ACCESS_TOKEN, 'size': 50}

print("Consultando a API do Zenodo para listar suas publicações...")
r = requests.get(ZENODO_API_URL, params=params)

if r.status_code == 200:
    depositions = r.json()
    if not depositions:
        print("Nenhuma publicação encontrada (Draft ou Publicada) nesta conta.")
    else:
        for dep in depositions:
            status = dep.get('state', 'unknown')
            title = dep.get('title', 'Sem Título')
            dep_id = dep.get('id')
            doi = dep.get('doi', 'Não gerado (Draft)')
            submitted = dep.get('submitted', False)
            
            # Check authors for ORCID
            creators = dep.get('metadata', {}).get('creators', [])
            has_orcid = any('orcid' in c for c in creators)
            
            print(f"ID: {dep_id} | Status: {'Publicado' if submitted else 'Rascunho (Draft)'} | ORCID Vinculado: {'Sim' if has_orcid else 'Não'}")
            print(f"  Título: {title}")
            print(f"  DOI: {doi}")
            print("-" * 50)
else:
    print(f"Erro ao acessar API: {r.status_code} - {r.text}")
