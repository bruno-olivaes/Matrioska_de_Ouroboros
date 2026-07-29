import os
import requests
import json

ACCESS_TOKEN = 'nnVyC34QyevrEUsUtshEcwKG68x02DAi1U8e7ttpnyQIPAxCTtQYL1wbagd8'
HEADERS = {"Content-Type": "application/json"}
PARAMS = {'access_token': ACCESS_TOKEN}

papers = [
    {
        "file": "Paper1_Ouroboros_Redes.pdf",
        "title": "Explosive Synchronization and Topological Resilience in Modulo-9 Bipartite Networks",
        "description": "This paper demonstrates that a restricted modulo-9 topological network (Ouroboros Topology) acts as a natural generator for explosive synchronization within the Kuramoto model. By separating oscillators into mutually exclusive chaotic currents, the system suppresses early synchronization. At a critical coupling, the network collapses into a fully synchronized swarm state instantaneously."
    },
    {
        "file": "Paper2_Ouroboros_Astrofisica.pdf",
        "title": "Acoustic Wave Expansion in the Cosmic Bulk: A Parametric Fit for DESI 2024 and Turnaround Predictions for Euclid",
        "description": "The standard cosmological model assumes a constant dark energy density, yet recent DESI 2024 measurements suggest a dynamic parameter. We propose that the dark energy tension is physically resolved by modeling cosmic expansion as a macroscopic acoustic wave resonating within a higher-dimensional bulk."
    },
    {
        "file": "Paper3_Ouroboros_Particulas.pdf",
        "title": "A Unified Mass Prediction for the Scalar Glueball (0++) via Lattice QCD and Closed-String Symmetry",
        "description": "The existence of a mass gap in Yang-Mills theory and the experimental detection of glueballs remain outstanding challenges. In this paper, we present a unified, falsifiable prediction for the mass of the fundamental scalar glueball (0++) by intersecting numerical results from Lattice QCD with the exact topological restriction of the Ouroboros model."
    },
    {
        "file": "Paper4_Ouroboros_Fluidos.pdf",
        "title": "Spectral Evidence for Global Regularity in Restricted 3D Navier-Stokes Flow Under Acoustic Boundary Constraints",
        "description": "The existence of global smooth solutions to the 3D Navier-Stokes equations remains a Millennium Prize Problem. We employ the Ouroboros Framework to demonstrate that when the fluid domain is constrained by modulo-9 acoustic resonance boundary conditions, the turbulent energy cascade is systematically bottlenecked."
    },
    {
        "file": "Paper5_Ouroboros_Unified_Framework.pdf",
        "title": "The Ouroboros Matryoshka: A Unified Topological Framework for Macroscopic Synchronization and Harmonic Confinement",
        "description": "Modern physics operates under deeply segregated mathematical models. In this overview paper, we present the Ouroboros Matryoshka framework—a unifying topological blueprint that leverages modulo-9 harmonic symmetries to solve macroscopic phase transitions and topological confinement."
    },
    {
        "file": "Paper6_Ouroboros_Matematica.pdf",
        "title": "The Universal Pisano Period of Second-Order Linear Recurrences in the Modulo-9 Ring",
        "description": "We generalize the Pisano period phenomenon to all second-order linear recurrence relations. Through computational brute-force and algebraic ring theory, we demonstrate that any sequence of this form fundamentally locks into a Pisano period of 24 in modulo-9 topology."
    },
    {
        "file": "Paper7_Ouroboros_Teia_Cosmica.pdf",
        "title": "Acoustic Forging of the Cosmic Web: A Cymatic Skeleton Requiring Gravitational Thickening",
        "description": "We explore a topological alternative to dark matter halos using the Ouroboros acoustic framework. A 3D standing acoustic wave simulation perfectly replicated the visual morphology of the cosmic web, revealing a fractal dimension of D_f = 1.331."
    },
    {
        "file": "Paper8_Ouroboros_Fronteiras_Nulas.pdf",
        "title": "The Boundaries of Topological Harmonics: Null Results in Quantum Chemistry and Genetic Codons",
        "description": "To establish the scientific validity of the Ouroboros framework, we publish the null results of applying the 3-6-9 harmonic geometry to quantum chemistry and molecular biology. These refutations prove the framework is not numerological pareidolia."
    },
    {
        "file": "Paper9_Ouroboros_Axiomas_Lean.pdf",
        "title": "Formal Verification of the Triadic Modulo-9 Topology in Lean 4",
        "description": "We publish the foundational axioms of the Ouroboros Matryoshka framework formalized in the Lean 4 proof assistant. The compiler confirms the theorem that multiplicative propagation strictly converges all integers to the equilibrium anchor."
    }
]

def upload_paper(paper):
    print(f"Creating deposit for {paper['title']}...")
    r = requests.post('https://zenodo.org/api/deposit/depositions', params=PARAMS, json={}, headers=HEADERS)
    if r.status_code >= 300:
        print("Error creating deposit", r.json())
        return
    
    deposition_id = r.json()['id']
    bucket_url = r.json()['links']['bucket']
    
    # Upload file
    filepath = paper['file']
    if not os.path.exists(filepath):
        print(f"File not found: {filepath}")
        return
        
    print(f"Uploading file {filepath}...")
    with open(filepath, "rb") as fp:
        r = requests.put(
            f"{bucket_url}/{filepath}",
            data=fp,
            params=PARAMS,
        )
    if r.status_code >= 300:
        print("Error uploading file", r.json())
        return

    # Add metadata
    print("Setting metadata...")
    data = {
        'metadata': {
            'title': paper['title'],
            'upload_type': 'publication',
            'publication_type': 'article',
            'description': paper['description'],
            'creators': [{'name': 'Matrioska de Ouroboros Research Program', 'affiliation': 'Independent Research'}],
            'access_right': 'open',
            'keywords': ['Ouroboros', 'Topology', 'Physics', 'Mathematics', 'Complex Networks', 'Cosmology']
        }
    }
    r = requests.put(f'https://zenodo.org/api/deposit/depositions/{deposition_id}', params=PARAMS, json=data, headers=HEADERS)
    if r.status_code >= 300:
        print("Error setting metadata", r.json())
        return
        
    print(f"SUCCESS! Draft created: https://zenodo.org/deposit/{deposition_id}")

for paper in papers:
    upload_paper(paper)
print("All papers uploaded as drafts!")
