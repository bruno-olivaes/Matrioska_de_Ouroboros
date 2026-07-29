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
    "Network": [
        "Y. Kuramoto, Self-entrainment of a population of coupled non-linear oscillators, Lect. Notes Phys. 39, 420-422 (1975).",
        "J. Gomez-Gardenes, S. Gomez, A. Arenas, and Y. Moreno, Explosive Synchronization Transitions in Scale-Free Networks, Phys. Rev. Lett. 106, 128701 (2011).",
        "R. Albert, H. Jeong, and A.-L. Barabasi, Error and attack tolerance of complex networks, Nature 406, 378-382 (2000)."
    ],
    "Astrofisica": [
        "DESI Collaboration, DESI 2024 VI: Cosmological Constraints, arXiv:2404.03002 [astro-ph.CO] (2024).",
        "M. Chevallier and D. Polarski, Accelerating Universes with Scaling Dark Matter, Int. J. Mod. Phys. D 10, 213 (2001)."
    ],
    "Astrophysics": [
        "DESI Collaboration, DESI 2024 VI: Cosmological Constraints, arXiv:2404.03002 [astro-ph.CO] (2024).",
        "M. Chevallier and D. Polarski, Accelerating Universes with Scaling Dark Matter, Int. J. Mod. Phys. D 10, 213 (2001)."
    ],
    "Particulas": [
        "A. Jaffe and E. Witten, Quantum Yang-Mills Theory, Clay Mathematics Institute (2006).",
        "C. J. Morningstar, The Glueball Spectrum, Phys. Rev. D 60, 034509 (1999)."
    ],
    "Particle": [
        "A. Jaffe and E. Witten, Quantum Yang-Mills Theory, Clay Mathematics Institute (2006).",
        "C. J. Morningstar, The Glueball Spectrum, Phys. Rev. D 60, 034509 (1999)."
    ],
    "Fluidos": [
        "C. L. Fefferman, Existence and smoothness of the Navier-Stokes equation, Clay Mathematics Institute (2006).",
        "U. Frisch, Turbulence: The Legacy of A. N. Kolmogorov, Cambridge University Press (1995)."
    ],
    "Fluid": [
        "C. L. Fefferman, Existence and smoothness of the Navier-Stokes equation, Clay Mathematics Institute (2006).",
        "U. Frisch, Turbulence: The Legacy of A. N. Kolmogorov, Cambridge University Press (1995)."
    ],
    "Matematica": [
        "D. D. Wall, Fibonacci Series Modulo m, The American Mathematical Monthly 67, 525-532 (1960).",
        "M. Renault, The Fibonacci Sequence Under Various Moduli, Master's Thesis, Wake Forest University (1996)."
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
        if key in title or key.lower() in title.lower():
            return refs
    return []

print("Buscando documentos para injetar referências...")
r = requests.get('https://zenodo.org/api/deposit/depositions', params=PARAMS)
deposits = r.json()

for d in deposits:
    metadata = d.get('metadata', {})
    title = metadata.get('title', '')
    
    refs = get_refs_for_title(title)
    if not refs:
        continue
        
    # Standard string array format for Zenodo references
    metadata['references'] = refs
    
    target_id = d['id']
    is_submitted = d['submitted']
    
    print(f"\nAtualizando referências em: {title[:40]}...")
    
    if is_submitted:
        edit_r = requests.post(f"https://zenodo.org/api/deposit/depositions/{target_id}/actions/edit", params=PARAMS)
        if edit_r.status_code >= 300:
            print("  -> Falha ao desbloquear", edit_r.json())
            continue
            
    res = requests.put(f"https://zenodo.org/api/deposit/depositions/{target_id}", params=PARAMS, json={'metadata': metadata}, headers=HEADERS)
    
    if res.status_code < 300:
        print(f"  -> Referências injetadas!")
        if is_submitted:
            pub_r = requests.post(f"https://zenodo.org/api/deposit/depositions/{target_id}/actions/publish", params=PARAMS)
            if pub_r.status_code < 300:
                print(f"  -> Republicado com sucesso.")
            else:
                print(f"  -> Falha ao republicar:", pub_r.json())
    else:
        # Fallback to dictionary format if string format is rejected
        metadata['references'] = [{"raw_reference": ref} for ref in refs]
        res2 = requests.put(f"https://zenodo.org/api/deposit/depositions/{target_id}", params=PARAMS, json={'metadata': metadata}, headers=HEADERS)
        if res2.status_code < 300:
            print(f"  -> Referências injetadas! (formato de dicionário)")
            if is_submitted:
                pub_r = requests.post(f"https://zenodo.org/api/deposit/depositions/{target_id}/actions/publish", params=PARAMS)
                if pub_r.status_code < 300:
                    print(f"  -> Republicado com sucesso.")
        else:
            print(f"  -> Falha ao injetar referências:", res.json())

print("\nProcesso de Injeção de Referências Finalizado!")
