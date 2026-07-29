# Ouroboros Core Engine

**Um ecossistema computacional open-source focado em Dinâmica de Fluidos, Mecânica Estatística (Orch-OR) e Teoria Quântica de Campos.**

A **Matrioska de Ouroboros** postula que a mecânica do universo é regida por uma topologia restritiva não-linear discreta (Módulo-9). Ao particionar redes complexas em correntes estocásticas $\{1,4,7\}$, $\{2,5,8\}$ e um gargalo estrutural limitante $\{3,6,9\}$, nós demonstramos que a natureza evita a infinidade térmica através do estrangulamento topológico, induzindo o confinamento acústico.

Este repositório contém a suíte de provas matemáticas (*in-silico*) desenvolvidas para suportar a tese submetida ao **Clay Mathematics Institute** e as provas biológicas para a fundamentação avançada do **Modelo Orch-OR (Penrose-Hameroff)**.

---

## 🧪 Suíte de Provas Computacionais (Deep Tech)

### 1. Dinâmica de Fluidos (Navier-Stokes)
* **Script:** `10_Pesquisa_Aplicada_DeepTech/ouroboros_cfd_lbm.py`
* **Descrição:** Simula a dinâmica de fluidos sobre a topologia Ouroboros usando o Método Lattice Boltzmann (D2Q9). O algoritmo prova o aprisionamento da subcamada viscosa pelas âncoras triádicas geométricas, resultando num drástico retardo da transição laminar sem violar a Condição de Não-Deslizamento (No-Slip). Fator chave para compreender o aprisionamento da Matriz Hessiana da Pressão e evitar singularidades em tempo finito.

### 2. Sincronização Explosiva e o Modelo Orch-OR
* **Script:** `10_Pesquisa_Aplicada_DeepTech/microtubule_kuramoto_test.py`
* **Descrição:** Modela os osciladores acoplados de Kuramoto rodando em banho térmico macroscópico de $310\text{ K}$. A simulação resolve a crítica do Limite de Tegmark para a teoria Orch-OR, provando que o ruído estocástico termodinâmico cerebral tensiona as "âncoras" topológicas das tubulinas, induzindo uma Sincronização Explosiva sem a necessidade de "resfriamento quântico".

### 3. O Teste Cristalográfico Cego (Biofísica)
* **Script:** `10_Pesquisa_Aplicada_DeepTech/microtubule_pdb_scanner.py`
* **Descrição:** Extrai as coordenadas atômicas de um microtúbulo real (PDB ID: 1JFF) e aplica detecção cega de agrupamento (Community Detection). O script prova numericamente que $\approx 5\%$ dos nós atômicos estruturais (Anéis Indol/Triptofano) controlam 100% da centralidade de intermediação (Betweenness Centrality), validando a arquitetura geométrica $\{3,6,9\}$ no nível molecular biológico.

---

## 🚀 Como Executar Localmente
Para testar as simulações em seu próprio laboratório e reproduzir os resultados submetidos nos *papers*:

```bash
git clone https://github.com/[seu-usuario]/ouroboros-core.git
cd ouroboros-core/10_Pesquisa_Aplicada_DeepTech
pip install numpy scipy matplotlib networkx urllib3

# 1. Provar o aprisionamento de fase macroscópico do cérebro (Orch-OR)
python microtubule_kuramoto_test.py

# 2. Rastrear o esqueleto topológico real da Tubulina Humana
python microtubule_pdb_scanner.py

# 3. Rodar a simulação do Limite de Escoamento Laminar (LBM)
python ouroboros_cfd_lbm.py
```

## 📜 Licença e Citações
Todos os códigos são distribuídos sob licença **Open Source (MIT)**. Os artigos acadêmicos (*papers* de Cosmologia, Teoria CPT, Dinâmica de Fluidos e Hodge) e a tese completa estão depositados publicamente no **Zenodo (DOI)** sob a autoria de **Bruno Luçardo Olivaes**. Ao utilizar estes modelos para aprofundamento ou reprodução acadêmica, solicita-se a devida citação do repositório DOI raiz.
