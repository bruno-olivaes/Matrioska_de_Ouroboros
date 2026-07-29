# PROJETO OUROBOROS FARMSCRAPER — SISTEMAS AGRÍCOLAS
## Hidroponia, Aeroponia, Frutíferas e Silvicultura Indoor
**Rev. 01 | 26/07/2026**

---

## 1. VISÃO GERAL DOS ANDARES AGRÍCOLAS (ZONA C)

A Zona C ocupa os **andares 11 a 25** da Torre Matrioska e é dividida em 4 sub-zonas por tipo de cultivo e pé-direito:

| Sub-Zona | Andares | Pé Direito | Sistema | Culturas Principais |
|----------|---------|------------|---------|---------------------|
| **C1 — Folhosas** | 11-14 | 3.5m (normal) | NFT + DWC | Alface, rúcula, espinafre, manjericão, coentro, microgreens |
| **C2 — Frutos** | 15-17 | 4.5m (duplo) | DWC + Gotejamento | Tomate, pepino, pimentão, morango, berinjela |
| **C3 — Raízes** | 18-19 | 3.5m (normal) | Aeroponia | Batata, cenoura, beterraba, rabanete, gengibre |
| **C4 — Frutíferas** | 20-22 | 7.0m (triplo) | Vasos + Gotejamento | Banana, mamão, maracujá, goiaba, acerola |
| **C5 — Árvores** | 23-25 | 10.5m (triplo) | Vasos + Solo engenheirado | Eucalipto anão, pau-balsa, bambu gigante, mogno africano (mudas) |

---

## 2. SUB-ZONA C1 — HIDROPONIA DE FOLHOSAS (Andares 11-14)

### 2.1 Layout do Andar-Tipo

```
┌──────────────────────────────────────────────────────┐
│                  ANDAR-TIPO C1                       │
│  ┌────────────────────────────────────────────────┐  │
│  │            CORREDOR CENTRAL (2.5m)             │  │
│  ├──────────────────┬─────────────────────────────┤  │
│  │   RACK NFT       │         RACK NFT            │  │
│  │   (6 níveis)     │         (6 níveis)           │  │
│  │   ← 4m →         │         ← 4m →               │  │
│  │                  │                              │  │
│  │  ╔══╗ ╔══╗ ╔══╗  │  ╔══╗ ╔══╗ ╔══╗            │  │
│  │  ║  ║ ║  ║ ║  ║  │  ║  ║ ║  ║ ║  ║            │  │
│  │  ║  ║ ║  ║ ║  ║  │  ║  ║ ║  ║ ║  ║            │  │
│  │  ║  ║ ║  ║ ║  ║  │  ║  ║ ║  ║ ║  ║            │  │
│  │  ║  ║ ║  ║ ║  ║  │  ║  ║ ║  ║ ║  ║            │  │
│  │  ║  ║ ║  ║ ║  ║  │  ║  ║ ║  ║ ║  ║            │  │
│  │  ╚══╝ ╚══╝ ╚══╝  │  ╚══╝ ╚══╝ ╚══╝            │  │
│  │                  │                              │  │
│  │  LED bars ───────│──LED bars ────────           │  │
│  ├──────────────────┼─────────────────────────────┤  │
│  │  TANQUE NUTRITIVO│  BOMBA + DOSADORA           │  │
│  │  (5 m³)         │  pH/EC/Temp sensors          │  │
│  └──────────────────┴─────────────────────────────┘  │
│  [NÚCLEO: Elevadores + Escada + Shafts]              │
└──────────────────────────────────────────────────────┘
```

### 2.2 Sistema NFT (Nutrient Film Technique)

| Parâmetro | Especificação |
|-----------|---------------|
| **Canais** | PVC 100mm ou polipropileno com tampa perfurada |
| **Inclinação** | 1-3% (1-3 cm por metro) |
| **Vazão** | 1-2 L/min por canal |
| **Comprimento do canal** | 6-10m (máximo para manter oxigênio) |
| **Nº de níveis por rack** | 6 (aproveitamento vertical do pé direito 3.5m) |
| **Espaçamento entre níveis** | 40-50 cm |
| **Espaçamento entre plantas** | 15-25 cm (conforme espécie) |

### 2.3 Iluminação LED

| Parâmetro | Especificação |
|-----------|---------------|
| **Tipo** | Full-spectrum LED bar (400-750 nm) |
| **PPFD alvo (folhosas)** | 200-400 µmol/m²/s |
| **Potência por barra** | 60-80W, comprimento 1.2m |
| **Posicionamento** | 1 barra por nível, a 20-30cm acima da copa |
| **Fotoperíodo** | 16h ON / 8h OFF (DLI: ~15-20 mol/m²/dia) |
| **Espectro predominante** | Azul (450nm) + Vermelho (660nm) + Branco quente (3000K) |
| **Dimmerização** | 0-100% via driver PWM controlado pela IA |

### 2.4 Solução Nutritiva

| Parâmetro | Valor Alvo | Faixa Aceitável |
|-----------|-----------|-----------------|
| **pH** | 5.8 | 5.5-6.2 |
| **EC** | 1.5 mS/cm | 1.2-2.0 mS/cm |
| **Temperatura** | 20°C | 18-22°C |
| **Oxigênio Dissolvido** | > 6 mg/L | > 5 mg/L |

**Macronutrientes (mg/L):**
| N (NO₃⁻) | P | K | Ca | Mg | S |
|-----------|---|---|----|----|---|
| 150-200 | 40-60 | 200-250 | 150-200 | 40-60 | 50-70 |

**Micronutrientes (mg/L):**
| Fe | Mn | Zn | B | Cu | Mo |
|----|----|----|---|----|----|
| 2-5 | 0.5-1 | 0.3-0.5 | 0.3-0.5 | 0.05-0.1 | 0.05-0.1 |

### 2.5 Produção Estimada (por andar)

| Cultura | Área Efetiva (m²) | Ciclos/ano | Produção (kg/ano) |
|---------|-------------------|-----------|-------------------|
| Alface | 1.800 | 12-15 | ~130.000 |
| Rúcula | 600 | 15-18 | ~40.000 |
| Espinafre | 300 | 10-12 | ~15.000 |
| Manjericão | 200 | 8-10 | ~8.000 |
| Microgreens | 100 | 24-30 | ~3.000 |

**Total 4 andares (C1): ~600-800 toneladas/ano de folhosas**

---

## 3. SUB-ZONA C2 — HIDROPONIA DE FRUTOS (Andares 15-17)

### 3.1 Sistema DWC (Deep Water Culture) + Gotejamento Vertical

| Parâmetro | Especificação |
|-----------|---------------|
| **DWC (tomates, pepinos)** | Bandejas flutuantes em tanques de 25-30cm profundidade |
| **Suporte vertical** | Treliças de aço inox + fios de arame para condução das plantas |
| **Gotejamento (morangos)** | Torres verticais (tipo ZipGrow) ou canaletas com gotejadores |
| **Pé direito** | 4.5m (duplo) — permite tomates indeterminados de até 3-4m |
| **PPFD alvo** | 400-600 µmol/m²/s (floração/frutificação requer mais luz) |
| **Fotoperíodo** | 14-16h ON / 8-10h OFF |
| **EC** | 2.5-3.5 mS/cm |
| **pH** | 5.8-6.2 |

### 3.2 Polinização

- **Abelhas Jataí (Tetragonisca angustula):** Sem ferrão, nativas do Brasil, ideais para ambiente fechado
- **Colmeias:** 2-3 colmeias por andar de frutificação
- **Alternativa mecânica:** Vibradores de polinização manual (para tomates)
- **Bônus:** Produção de mel (~50-100 kg/ano por colmeia)

### 3.3 Produção Estimada (3 andares)

| Cultura | Produção (kg/ano) |
|---------|-------------------|
| Tomate | ~120.000 |
| Pepino | ~50.000 |
| Pimentão | ~30.000 |
| Morango | ~15.000 |
| Berinjela | ~10.000 |

**Total C2: ~200-250 toneladas/ano**

---

## 4. SUB-ZONA C3 — AEROPONIA DE RAÍZES (Andares 18-19)

### 4.1 Sistema Aeropônico

| Parâmetro | Especificação |
|-----------|---------------|
| **Princípio** | Raízes suspensas no ar, nebulizadas com solução nutritiva |
| **Câmara** | Caixas opacas seladas (evitar algas), polipropileno |
| **Nebulização** | Bicos de 50-80 µm, pressão 80-100 PSI |
| **Intervalo de rega** | 3-5 segundos a cada 3-5 minutos |
| **Vantagem para tubérculos** | Sem solo → colheita limpa + múltiplas colheitas por planta (batata: até 10× a produção normal) |

### 4.2 Culturas e Produção

| Cultura | Ciclo (dias) | Produção (kg/m²/ano) | Total 2 andares (kg/ano) |
|---------|-------------|---------------------|-------------------------|
| Batata | 90-120 | 50-80 | ~60.000 |
| Cenoura | 70-90 | 30-50 | ~25.000 |
| Beterraba | 60-80 | 25-40 | ~15.000 |
| Gengibre | 120-180 | 15-20 | ~5.000 |

**Total C3: ~100-120 toneladas/ano**

---

## 5. SUB-ZONA C4 — FRUTÍFERAS TROPICAIS (Andares 20-22)

### 5.1 Espécies e Requisitos

| Espécie | Altura Adulta | Vaso (L) | Peso Total (kg) | Produção (kg/planta/ano) |
|---------|---------------|----------|-----------------|-------------------------|
| **Banana (Nanica)** | 2.5-4.0m | 300-500 | 400-700 | 15-25 |
| **Mamão (Papaya)** | 2.0-3.5m | 200-300 | 300-500 | 30-50 |
| **Maracujá** | Trepadeira (3-5m) | 100-200 | 150-300 | 10-20 |
| **Goiaba** | 2.0-3.0m | 200-300 | 300-500 | 20-40 |
| **Acerola** | 1.5-2.5m | 100-200 | 150-300 | 15-30 |
| **Limão (Meyer)** | 1.5-2.5m | 150-250 | 200-400 | 10-20 |

### 5.2 Substrato para Vasos Grandes

| Componente | Proporção | Função |
|-----------|-----------|---------|
| Fibra de coco | 40% | Retenção hídrica + estrutura |
| Perlita expandida | 25% | Drenagem + aeração |
| Vermiculita | 15% | Retenção de nutrientes (CTC) |
| Composto orgânico (do biodigestor) | 15% | Nutrientes de liberação lenta |
| Polímero hidrorretentor | 5% | Reduz frequência de irrigação |

### 5.3 Ambiente Controlado

| Parâmetro | Valor |
|-----------|-------|
| Temperatura | 24-30°C (tropical) |
| Umidade Relativa | 60-80% |
| PPFD | 600-900 µmol/m²/s |
| Fotoperíodo | 12-14h (simula trópico) |
| CO₂ | 800-1.200 ppm |
| Irrigação | Gotejamento automatizado, 2-4 L/planta/dia |

### 5.4 Produção Estimada (3 andares)

~80-120 toneladas/ano de frutas tropicais variadas

---

## 6. SUB-ZONA C5 — SILVICULTURA INDOOR (Andares 23-25)

### 6.1 Estratégia: Modelo Híbrido

> [!IMPORTANT]
> Crescer árvores de madeira completamente indoor até a maturidade é o aspecto mais experimental e desafiador do projeto. A estratégia adotada é um **modelo híbrido em três trilhas:**

**Trilha 1 — Viveiro Acelerado (Mudas para Venda/Transplante)**
- Mudas crescem **6× mais rápido** indoor vs outdoor
- 40-50cm em 90 dias (vs 18 meses em campo)
- Produção de mudas de alto valor para reflorestamento
- Espécies: Mogno Africano, Teca, Cedro Rosa, Ipê

**Trilha 2 — Espécies de Crescimento Ultra-Rápido (Maturação Indoor)**
- Espécies que atingem tamanho utilizável em 3-7 anos
- Foco em madeira leve e de processamento rápido

| Espécie | Crescimento | Uso | Tempo até Corte |
|---------|------------|-----|----------------|
| **Bambu Gigante (Dendrocalamus)** | Até 1m/dia (condições ideais) | Construção, móveis, papel | 3-5 anos |
| **Paulownia** | 3-5m/ano | Madeira leve, compensados | 5-7 anos |
| **Eucalipto Anão/Híbrido** | 2-3m/ano | Celulose, lenha, cavaco | 5-7 anos |
| **Pau-balsa** | 3-5m/ano | Madeira ultra-leve, modelismo, isolamento | 4-6 anos |

**Trilha 3 — Madeira por Cultura de Tecidos (Lab-Grown Wood)**
- Pesquisa emergente: crescimento de tecido lenhoso (xilema) em biorreatores
- Sem necessidade de árvore inteira
- Potencial futuro para integração no andar de P&D (Zona D)

### 6.2 Configuração dos Andares de Árvores

| Parâmetro | Especificação |
|-----------|---------------|
| **Pé direito** | 10.5m (equivalente a 3 andares convencionais) |
| **Vasos** | Concreto ou fibra de vidro, 1-2 m³ por unidade |
| **Solo Engenheirado** | 40% cascalho lavado + 30% solo orgânico + 20% perlita + 10% polímero |
| **Nº árvores por andar** | 60-100 (espaçamento 2-3m para dominância apical) |
| **Iluminação** | LED high-bay industrial, 600-1.000 µmol/m²/s |
| **Suporte estrutural** | Vigas treliça Vierendeel a cada 8m, laje reforçada 8.0 kN/m² |
| **Ventilação** | Forte circulação de ar para simular vento (fortalece tronco) |

### 6.3 Produção Estimada (3 andares)

| Produto | Quantidade/ano |
|---------|---------------|
| Mudas de alto valor (Trilha 1) | 50.000-100.000 unidades |
| Bambu colmos maduros (Trilha 2) | 500-1.000 colmos |
| Madeira leve — Paulownia/Pau-balsa (Trilha 2) | 30-50 m³ |
| Eucalipto (cavaco/lenha) (Trilha 2) | 20-40 m³ |

---

## 7. INTEGRAÇÃO AQUAPÔNICA (Ciclo Planta ↔ Peixe)

### 7.1 Fluxo do Sistema

```
TANQUES DE PEIXES (Subsolo S2)
        │
        ▼
Água rica em NH₃ + NH₄⁺
        │
        ▼
BIOFILTRO NITRIFICANTE
(Bactérias Nitrosomonas: NH₃ → NO₂⁻)
(Bactérias Nitrobacter: NO₂⁻ → NO₃⁻)
        │
        ▼
ANDARES DE HIDROPONIA (Zona C1-C2)
(Plantas absorvem NO₃⁻ + minerais)
        │
        ▼
Água filtrada e limpa
        │
        ▼
RETORNO AOS TANQUES (loop fechado)
```

### 7.2 Dimensionamento do Biofiltro

| Parâmetro | Valor |
|-----------|-------|
| Biomassa de peixes | ~50 toneladas (no pico) |
| Ração diária | ~750 kg/dia (1.5% do peso vivo) |
| TAN produzido | ~30 kg/dia (40g por kg de ração) |
| Área de biofiltro | ~200 m² de mídia (MBBR ou cascalho expandido) |
| Tempo de retenção hidráulica | 30-60 minutos |

### 7.3 Proporção Peixe:Planta (Regra Geral)

- Para cada **1 kg de ração diária**, suporta-se **~7-10 m² de cultivo em hidroponia**
- 750 kg ração/dia → ~5.000-7.500 m² de cultivo suportado pela aquaponia
- Isso complementa (não substitui) a fertirrigação convencional dos andares mais altos

---

## 8. CALENDÁRIO DE COLHEITA ANUAL (SAFRA CONTÍNUA)

| Mês | C1 (Folhosas) | C2 (Frutos) | C3 (Raízes) | C4 (Frutas) | C5 (Árvores) |
|-----|---------------|-------------|-------------|-------------|---------------|
| Jan | ✅ Colheita 1 | ✅ Tomate T1 | ✅ Batata B1 | 🍌 Banana | 🌱 Plantio M1 |
| Fev | ✅ Colheita 2 | ✅ Pepino P1 | ✅ Cenoura C1 | 🍈 Mamão | 🌱 |
| Mar | ✅ Colheita 3 | ✅ Morango S1 | ✅ Beterraba | 🍋 Limão | 🌱 |
| Abr | ✅ Colheita 4 | ✅ Tomate T2 | ✅ Batata B2 | 🍌 Banana | 🌿 Crescimento |
| Mai | ✅ Colheita 5 | ✅ Pimentão | ✅ Cenoura C2 | 🫐 Acerola | 🌿 |
| Jun | ✅ Colheita 6 | ✅ Pepino P2 | ✅ Gengibre | 🍈 Mamão | 🌿 |
| Jul | ✅ Colheita 7 | ✅ Tomate T3 | ✅ Batata B3 | 🍌 Banana | 🌿 |
| Ago | ✅ Colheita 8 | ✅ Morango S2 | ✅ Cenoura C3 | 🫐 Goiaba | 🌿 |
| Set | ✅ Colheita 9 | ✅ Pimentão | ✅ Beterraba | 🍈 Mamão | 🌿 |
| Out | ✅ Colheita 10 | ✅ Tomate T4 | ✅ Batata B4 | 🍌 Banana | 🌿 |
| Nov | ✅ Colheita 11 | ✅ Pepino P3 | ✅ Cenoura C4 | 🍋 Limão | 🌿 |
| Dez | ✅ Colheita 12 | ✅ Morango S3 | ✅ Gengibre | 🫐 Maracujá | 🎄 Mudas prontas |

> **Safra contínua o ano inteiro** — Sem dependência de estação, clima ou chuva. Este é o poder do ambiente controlado.
