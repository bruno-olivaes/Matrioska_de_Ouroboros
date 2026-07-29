import requests

ACCESS_TOKEN = 'nnVyC34QyevrEUsUtshEcwKG68x02DAi1U8e7ttpnyQIPAxCTtQYL1wbagd8'
HEADERS = {"Content-Type": "application/json"}
PARAMS = {'access_token': ACCESS_TOKEN, 'size': 100}

refs_map = {
    "Redes": [
        "Y. Kuramoto, Self-entrainment of a population of coupled non-linear oscillators, Lect. Notes Phys. 39, 420-422 (1975).",
        "J. Gomez-Gardenes, S. Gomez, A. Arenas, and Y. Moreno, Explosive Synchronization Transitions in Scale-Free Networks, Phys. Rev. Lett. 106, 128701 (2011).",
        "R. Albert, H. Jeong, and A.-L. Barabasi, Error and attack tolerance of complex networks, Nature 406, 378-382 (2000)."
    ],
    "DESI": [
        "DESI Collaboration, DESI 2024 VI: Cosmological Constraints, arXiv:2404.03002 [astro-ph.CO] (2024).",
        "M. Chevallier and D. Polarski, Accelerating Universes with Scaling Dark Matter, Int. J. Mod. Phys. D 10, 213 (2001)."
    ],
    "Glueball": [
        "A. Jaffe and E. Witten, Quantum Yang-Mills Theory, Clay Mathematics Institute (2006).",
        "C. J. Morningstar, The Glueball Spectrum, Phys. Rev. D 60, 034509 (1999)."
    ],
    "Navier-Stokes": [
        "C. L. Fefferman, Existence and smoothness of the Navier-Stokes equation, Clay Mathematics Institute (2006).",
        "U. Frisch, Turbulence: The Legacy of A. N. Kolmogorov, Cambridge University Press (1995)."
    ],
    "Pisano": [
        "D. D. Wall, Fibonacci Series Modulo m, The American Mathematical Monthly 67, 525-532 (1960).",
        "M. Renault, The Fibonacci Sequence Under Various Moduli, Master's Thesis, Wake Forest University (1996)."
    ],
    "Lean": [
        "L. de Moura and S. Ullrich, The Lean 4 Theorem Prover and Programming Language, CADE 28 (2021)."
    ]
}

def get_refs_for_title(title):
    for key, refs in refs_map.items():
        if key.lower() in title.lower():
            return refs
    return []

print("Injetando referências restantes...")
r = requests.get('https://zenodo.org/api/deposit/depositions', params=PARAMS)
deposits = r.json()

count = 0
for d in deposits:
    metadata = d.get('metadata', {})
    title = metadata.get('title', '')
    
    refs = get_refs_for_title(title)
    if not refs:
        continue
        
    # Check if already has references to save API calls
    if 'references' in metadata and len(metadata['references']) == len(refs):
        continue
        
    metadata['references'] = refs
    
    target_id = d['id']
    is_submitted = d['submitted']
    
    print(f"\nAtualizando referências em: {title[:40]}...")
    
    if is_submitted:
        edit_r = requests.post(f"https://zenodo.org/api/deposit/depositions/{target_id}/actions/edit", params=PARAMS)
        if edit_r.status_code >= 300:
            continue
            
    res = requests.put(f"https://zenodo.org/api/deposit/depositions/{target_id}", params=PARAMS, json={'metadata': metadata}, headers=HEADERS)
    if res.status_code < 300:
        print(f"  -> Referências injetadas!")
        count += 1
        if is_submitted:
            requests.post(f"https://zenodo.org/api/deposit/depositions/{target_id}/actions/publish", params=PARAMS)

print(f"\nFeito! {count} documentos atualizados com suas bibliografias.")
