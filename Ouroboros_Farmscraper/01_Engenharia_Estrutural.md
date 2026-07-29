# PROJETO OUROBOROS FARMSCRAPER — DOCUMENTO TÉCNICO DE ENGENHARIA ESTRUTURAL
**Rev. 01 | 26/07/2026**

---

## 1. DADOS GERAIS DO EMPREENDIMENTO

| Parâmetro | Valor |
|-----------|-------|
| **Nome** | Torre Matrioska — Ouroboros Farmscraper |
| **Uso** | Agricultura vertical + Pecuária + Aquacultura + Comércio |
| **Nº de Pavimentos** | 30 acima do solo + 3 subsolos |
| **Altura Total Estimada** | ~155 metros (incluindo cobertura técnica) |
| **Área do Terreno Mínima** | 3.000 m² (50m × 60m) |
| **Área Construída Total** | ~45.000 m² |
| **Classificação de Uso** | Industrial Agrícola / Uso Misto |
| **Vida Útil de Projeto** | 50 anos (Cat. II — ABNT NBR 15575) |

---

## 2. SISTEMA ESTRUTURAL

### 2.1 Tipologia Escolhida: Sistema Misto (Concreto + Aço)

A combinação foi escolhida porque:
- **Concreto armado/protendido** resiste melhor a ambientes corrosivos (amônia, umidade, dejetos) e oferece massa térmica natural para estabilidade climática
- **Estruturas metálicas (aço)** permitem grandes vãos nos andares agrícolas sem pilares intermediários, facilitando o manejo de máquinas e racks de cultivo

### 2.2 Elementos Estruturais

#### Núcleo Central (Core)
- **Material:** Concreto armado fck ≥ 40 MPa
- **Função:** Contraventamento (estabilidade lateral), caixa de elevadores (4 elevadores de carga + 2 de passageiros), escadarias pressurizadas, shafts de instalações (dutos HVAC, tubulações, fiação)
- **Geometria:** Retangular ~12m × 8m, paredes de 30-40cm de espessura
- **Comportamento:** O núcleo absorve 60-70% das forças laterais (vento + sismo)

#### Pilares Perimetrais
- **Material:** Concreto armado fck ≥ 40 MPa ou Concreto Protendido nos andares inferiores
- **Seção Típica:**
  - Subsolos e Zona A (andares 1-5): 80cm × 80cm ou Ø 90cm (carga extrema)
  - Zona B (andares 6-10): 60cm × 60cm
  - Zona C (andares 11-25): 50cm × 50cm
  - Zona D (andares 26-30): 40cm × 40cm
- **Espaçamento:** Grade de 8m × 8m (vãos livres de 8m permitem manobra de equipamentos)

#### Vigas Principais
- **Zonas de carga normal (B, C vegetais, D):** Vigas de aço perfil I (W610 × 155 ou similar)
- **Zonas de carga pesada (A pecuária, C árvores):** Vigas de concreto protendido — seção 40cm × 80cm ou vigas treliça de aço para andares de pé direito triplo
- **Andares de pé direito triplo (10.5m):** Treliças Vierendeel em aço — permitem passagem de dutos e circulação através da alma da treliça

#### Lajes
- **Subsolo:** Laje maciça de concreto impermeável — espessura 30-40cm, com aditivo cristalizante + membrana PEAD
- **Pecuária (Zona A):** Laje nervurada protendida — espessura equivalente 35cm, com caimento de 1-2% para drenagem de dejetos
- **Agricultura (Zona C):** Laje steel deck (laje mista aço-concreto) — espessura 15cm, leve e rápida de executar
- **Pé direito triplo:** Lajes só nas cotas de piso (a cada 10.5m), com aberturas para passagem de troncos e copas de árvores onde necessário

#### Fundação
- **Tipo:** Radier estaqueado (laje de fundação contínua apoiada sobre estacas)
- **Estacas:** Hélice contínua monitorada — diâmetro Ø 60-80cm, comprimento 20-30m (conforme sondagem SPT/CPT)
- **Capacidade por estaca:** 1.500-3.000 kN (a definir por ensaio geotécnico)
- **Radier:** Espessura 1.2-1.5m, fck ≥ 40 MPa, com sistema de drenagem e rebaixamento de lençol freático (well-point)

---

## 3. CARGAS DE PROJETO

### 3.1 Cargas Permanentes (Dead Loads — G)

| Elemento | Peso (kN/m²) | Referência |
|----------|-------------|------------|
| Peso próprio laje nervurada (h=35cm) | 4.5 | NBR 6120 |
| Peso próprio laje steel deck (h=15cm) | 2.5 | Fabricante |
| Peso próprio laje maciça subsolo (h=40cm) | 10.0 | NBR 6120 |
| Contrapiso + impermeabilização | 1.0-2.0 | NBR 6120 |
| Instalações fixas (tubulações, racks, etc.) | 0.5-1.5 | Estimativa |
| Paredes divisórias leves | 0.5-1.0 | NBR 6120 |

### 3.2 Cargas Variáveis (Live Loads — Q) por Zona

| Zona | Ocupação | Carga Viva (kN/m²) | Justificativa |
|------|----------|---------------------|---------------|
| **S — Aquacultura** | Tanques cheios + peixes + equipamentos | **15.0** | Água: 10 kN/m³ × 1.5m profundidade = 15 kN/m² |
| **S — Energia** | Biodigestor + baterias + geradores | **10.0** | Equipamentos industriais pesados |
| **A — Suínos** | Animais + esterco + alimentadores | **5.0** | BS 5502-22 / Livestock building codes |
| **A — Bovinos** | Animais + esterco + cochos | **7.0** | Vaca adulta: ~600kg em 3.5m² = ~1.7 kN/m² + esterco + equipamento |
| **A — Ovinos** | Animais + camas + comedouros | **3.5** | Peso individual menor |
| **B — Aves** | Aviários multi-nível + ninhos + cama | **2.5** | Aves leves, mas cama acumula peso |
| **B — Processamento** | Câmaras frias + equipamentos industriais | **5.0** | Refrigeração industrial |
| **C — Hidroponia (folhosas)** | Racks + bandejas + solução nutritiva | **3.0** | Peso distribuído em racks de 4-6 andares |
| **C — Hidroponia (frutos)** | DWC + treliças + plantas maduras | **4.0** | Tanques de 20-30cm + peso dos frutos |
| **C — Frutíferas (pé triplo)** | Vasos 200-500L + substrato + árvore | **6.0** | Cada vaso = 300-700 kg |
| **C — Árvores (pé triplo)** | Vasos 1-2m³ + solo + árvore madura | **8.0** | Cada unidade = 500-2000 kg |
| **D — Escritórios/Comercial** | Mobiliário + pessoas + equipamentos | **2.0** | NBR 6120 Tab. 2 |
| **D — Mercado** | Prateleiras + estoque + circulação | **3.0** | NBR 6120 Tab. 2 |

### 3.3 Cargas Ambientais

#### Vento (conforme ABNT NBR 6123)
- Velocidade básica (V₀): Conforme isopletas da região (ex: São Paulo V₀ = 40 m/s)
- Fator topográfico (S₁): 1.0 (terreno plano)
- Fator de rugosidade (S₂): Categoria IV (centro urbano) / Classe C (>50m)
- Fator estatístico (S₃): 1.0 (edificações normais)
- **Pressão de vento resultante:** Calculada por pavimento, crescente com altura

#### Sísmica (conforme ABNT NBR 15421)
- Classe de importância: II
- Zona sísmica: Conforme localização (Brasil = Zona 0 na maior parte, mas verificar)
- Para regiões com atividade: Método da força horizontal equivalente

### 3.4 Combinações de Cargas (conforme NBR 8681)

**Estado Limite Último (ELU):**
```
Fd = γg × Gk + γq × (Qk,1 + Σ ψ₀ × Qk,i) + γw × Wk
```

Onde:
- γg = 1.4 (cargas permanentes)
- γq = 1.5 (cargas variáveis)
- γw = 1.4 (vento)
- ψ₀ = 0.5-0.7 (fator de combinação)

**Estado Limite de Serviço (ELS):**
- Flecha máxima de vigas: L/250 (L = vão)
- Deslocamento lateral do edifício: H/500 (H = altura total)

---

## 4. DETALHES ESPECIAIS DE PROJETO

### 4.1 Impermeabilização do Subsolo
- **Sistema triplo:**
  1. Concreto com aditivo cristalizante (tipo Xypex/Penetron)
  2. Membrana de PEAD 2.0mm (lado externo — contra pressão de água do solo)
  3. Revestimento epóxi food-grade (lado interno dos tanques)
- **Juntas de concretagem:** Waterstops de PVC nos encontros laje-parede
- **Dreno:** Sistema de drenagem perimetral com bombas de recalque

### 4.2 Proteção contra Corrosão
- **Zonas de pecuária:** Cobrimento de armadura mínimo de 4.0 cm (classe de agressividade IV — NBR 6118)
- **Pintura protetiva:** Estruturas metálicas com sistema de pintura industrial: primer epóxi + acabamento poliuretano (espessura total ≥ 250 µm)
- **Pisos:** Revestimento em resina epóxi autonivelante nas áreas de pecuária e processamento
- **Aço inox 304/316:** Para todos os elementos metálicos em contato direto com água, dejetos ou produtos alimentícios

### 4.3 Proteção contra Incêndio
- Classificação de risco: Médio/Alto (presença de material orgânico + biogás)
- Compartimentação: Cada zona é um compartimento de incêndio independente
- Resistência ao fogo: TRRF 120 minutos (andares inferiores), 90 min (superiores)
- Sprinklers automáticos em todos os pavimentos
- Sistema de detecção e alarme endereçável
- Rotas de fuga protegidas via escadarias pressurizadas no núcleo

### 4.4 Vibração e Cargas Dinâmicas
- **Gado bovino:** Movimentação de rebanho gera carga dinâmica de impacto. Fator de amplificação dinâmica: 1.3-1.5× sobre a carga estática
- **Equipamentos rotativos:** Bombas e compressores HVAC montados sobre bases anti-vibratórias (spring isolators)
- **Frequência natural da estrutura:** Verificação para evitar ressonância com equipamentos (f natural > 1.5 × f excitação)

---

## 5. RESUMO DE MATERIAIS PRINCIPAIS

| Material | Especificação | Aplicação |
|----------|--------------|-----------|
| Concreto | C40-C50 (fck 40-50 MPa), classe de agressividade IV | Núcleo, pilares, fundação |
| Aço (armadura) | CA-50 (fy = 500 MPa) | Armaduras passivas |
| Aço (protensão) | CP-190 RB | Vigas e lajes protendidas |
| Aço estrutural | ASTM A572 Gr. 50 (fy = 345 MPa) | Vigas, treliças, steel deck |
| Aço inox | AISI 304 / 316L | Tanques, tubulações, acabamentos |
| Impermeabilização | Membrana PEAD 2.0mm + Aditivo cristalizante | Subsolo e tanques |
| Estacas | Concreto fck ≥ 20 MPa (hélice contínua) | Fundação profunda |

---

## 6. NORMAS TÉCNICAS DE REFERÊNCIA

| Norma | Título |
|-------|--------|
| ABNT NBR 6118 | Projeto de estruturas de concreto — Procedimento |
| ABNT NBR 8800 | Projeto de estruturas de aço e de estruturas mistas aço-concreto |
| ABNT NBR 6120 | Ações para o cálculo de estruturas de edificações |
| ABNT NBR 6122 | Projeto e execução de fundações |
| ABNT NBR 6123 | Forças devidas ao vento em edificações |
| ABNT NBR 8681 | Ações e segurança nas estruturas |
| ABNT NBR 15421 | Projeto de estruturas resistentes a sismos |
| ABNT NBR 15575 | Edificações habitacionais — Desempenho |
| ABNT NBR 9077 | Saídas de emergência em edifícios |
| BS 5502-22 | Buildings and structures for agriculture (livestock) |
| ACI 318 | Building Code Requirements for Structural Concrete |
