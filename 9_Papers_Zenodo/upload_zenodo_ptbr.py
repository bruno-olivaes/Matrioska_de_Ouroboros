import os
import requests
import json

ACCESS_TOKEN = 'nnVyC34QyevrEUsUtshEcwKG68x02DAi1U8e7ttpnyQIPAxCTtQYL1wbagd8'
HEADERS = {"Content-Type": "application/json"}
PARAMS = {'access_token': ACCESS_TOKEN}

papers = [
    {
        "file": "Paper1_Ouroboros_Redes.pdf",
        "title": "Sincronização Explosiva e Resiliência Topológica em Redes Bipartidas Módulo-9",
        "description": "Este artigo demonstra que uma rede topológica restrita em módulo-9 (Topologia Ouroboros) atua como um gerador natural de sincronização explosiva dentro do modelo de Kuramoto. Ao separar osciladores em correntes caóticas mutuamente exclusivas, o sistema suprime a sincronização inicial. Em um acoplamento crítico, a rede colapsa instantaneamente para um estado de enxame totalmente sincronizado."
    },
    {
        "file": "Paper2_Ouroboros_Astrofisica.pdf",
        "title": "Expansão de Ondas Acústicas no Bulk Cósmico: Um Ajuste Paramétrico para o DESI 2024 e Previsões de Reversão para o Euclid",
        "description": "O modelo cosmológico padrão assume uma densidade de energia escura constante, porém medições recentes do DESI 2024 sugerem um parâmetro dinâmico. Propomos que a tensão da energia escura é fisicamente resolvida modelando a expansão cósmica como uma onda acústica macroscópica ressoando em um bulk de dimensões extras."
    },
    {
        "file": "Paper3_Ouroboros_Particulas.pdf",
        "title": "Uma Previsão de Massa Unificada para o Glueball Escalar (0++) via Lattice QCD e Simetria de Cordas Fechadas",
        "description": "A existência de um mass gap na teoria de Yang-Mills e a detecção experimental de glueballs permanecem como desafios pendentes. Neste artigo, apresentamos uma previsão unificada e falsificável para a massa do glueball escalar (0++) ao cruzar resultados numéricos de Lattice QCD com a restrição topológica exata do modelo Ouroboros."
    },
    {
        "file": "Paper4_Ouroboros_Fluidos.pdf",
        "title": "Evidência Espectral de Regularidade Global no Fluxo 3D de Navier-Stokes Restrito Sob Condições de Contorno Acústicas",
        "description": "A existência de soluções globais suaves para as equações de Navier-Stokes 3D permanece um Problema do Milênio. Empregamos o Framework Ouroboros para demonstrar que, quando o domínio do fluido é restrito por condições de contorno de ressonância acústica módulo-9, a cascata de energia turbulenta é sistematicamente estrangulada."
    },
    {
        "file": "Paper5_Ouroboros_Unified_Framework.pdf",
        "title": "A Matrioska de Ouroboros: Um Framework Topológico Unificado para Sincronização Macroscópica e Confinamento Harmônico",
        "description": "A física moderna opera sob modelos matemáticos profundamente segregados. Neste artigo de visão geral, apresentamos a Matrioska de Ouroboros — um modelo topológico unificador que utiliza simetrias harmônicas módulo-9 para resolver transições de fase macroscópicas e o confinamento topológico em múltiplas escalas."
    },
    {
        "file": "Paper6_Ouroboros_Matematica.pdf",
        "title": "O Período Universal de Pisano de Recorrências Lineares de Segunda Ordem no Anel Módulo-9",
        "description": "Generalizamos o fenômeno do período de Pisano para todas as relações de recorrência linear de segunda ordem. Através de força bruta computacional e teoria algébrica de anéis, demonstramos que qualquer sequência dessa forma fundamentalmente se prende a um ciclo harmônico de Pisano de 24 passos na topologia módulo-9."
    },
    {
        "file": "Paper7_Ouroboros_Teia_Cosmica.pdf",
        "title": "Forja Acústica da Teia Cósmica: Um Esqueleto Cimático Requerendo Espessamento Gravitacional",
        "description": "Exploramos uma alternativa topológica aos halos de matéria escura usando o framework acústico de Ouroboros. Uma simulação de onda acústica estacionária 3D replicou perfeitamente a morfologia visual da teia cósmica, revelando uma dimensão fractal de D_f = 1.331, estabelecendo que o som cria o molde e a gravidade o preenche."
    },
    {
        "file": "Paper8_Ouroboros_Fronteiras_Nulas.pdf",
        "title": "As Fronteiras da Harmônica Topológica: Resultados Nulos na Química Quântica e nos Códons Genéticos",
        "description": "Para estabelecer a validade científica do modelo Ouroboros, publicamos os resultados nulos da aplicação da geometria harmônica 3-6-9 à química quântica (isótopos) e à biologia molecular (DNA). Essas refutações atestam o rigor científico da teoria, provando que o framework não é uma pareidolia numerológica arbitrária."
    },
    {
        "file": "Paper9_Ouroboros_Axiomas_Lean.pdf",
        "title": "Verificação Formal da Topologia Triádica Módulo-9 em Lean 4",
        "description": "Publicamos os axiomas fundamentais do framework da Matrioska de Ouroboros formalizados no assistente de prova lógico Lean 4. O compilador confirma o teorema matemático de que a propagação multiplicativa converge estritamente todos os inteiros para a âncora de equilíbrio."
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
            'creators': [{'name': 'Programa de Pesquisa Matrioska de Ouroboros', 'affiliation': 'Pesquisa Independente'}],
            'access_right': 'open',
            'keywords': ['Ouroboros', 'Topologia', 'Física', 'Matemática', 'Redes Complexas', 'Cosmologia']
        }
    }
    r = requests.put(f'https://zenodo.org/api/deposit/depositions/{deposition_id}', params=PARAMS, json=data, headers=HEADERS)
    if r.status_code >= 300:
        print("Error setting metadata", r.json())
        return
        
    print(f"SUCCESS! Draft created: https://zenodo.org/deposit/{deposition_id}")

for paper in papers:
    upload_paper(paper)
print("All Portuguese papers uploaded as drafts!")
