# PROJETO OUROBOROS FARMSCRAPER — SISTEMAS MEP
## (Mecânico / Elétrico / Hidráulico / Pluvial)
**Rev. 01 | 26/07/2026**

---

## 1. SISTEMA ELÉTRICO E ENERGIA

### 1.1 Demanda de Potência

| Subsistema | Potência (kW) | % do Total | Observação |
|------------|--------------|------------|------------|
| **LEDs Agrícolas** | 1.500 | 55% | ~100 W/m² × 15.000 m² cultivo |
| **HVAC (Climatização)** | 650 | 24% | Chillers + UTAs + Exaustores |
| **Bombas Hidráulicas** | 120 | 4% | Recirculação aquaponia + irrigação |
| **Elevadores de Carga** | 80 | 3% | 4 elevadores × 20 kW cada |
| **Câmaras Frias** | 100 | 4% | -18°C a -25°C (processamento) |
| **Automação / IA / TI** | 50 | 2% | Servidores, sensores, câmeras |
| **Iluminação Geral + Segurança** | 50 | 2% | Corredores, escritórios, CFTV |
| **Alimentadores Automáticos** | 30 | 1% | Pecuária + aquacultura |
| **Biodigestor + Tratamento** | 70 | 3% | Agitadores, compressores, UV |
| **Reserva (20%)** | 470 | — | Margem de segurança |
| **TOTAL** | **~2.820 kW** | **100%** | **Demanda máxima com reserva** |

### 1.2 Geração de Energia On-Site

| Fonte | Capacidade | Produção Anual Est. | Observação |
|-------|-----------|---------------------|------------|
| **Painéis Fotovoltaicos** | 400 kWp | ~600 MWh/ano | Cobertura (2.000m²) + Fachada Sul (1.000m²). Módulos bifaciais 550W |
| **Turbinas Eólicas Verticais** | 50 kW | ~100 MWh/ano | 4-6 turbinas VAWT na cobertura |
| **Biodigestor CHP** | 300 kW | ~2.000 MWh/ano | Motor de cogeração: 40% eletricidade + 40% calor (recuperado para HVAC) |
| **TOTAL ON-SITE** | **~750 kW** | **~2.700 MWh/ano** | **~30% da demanda anual** |

**Demanda anual total estimada:** ~9.000 MWh/ano
**Suprido pela rede:** ~6.300 MWh/ano (70%)

### 1.3 Distribuição Elétrica

- **Entrada de energia:** Subestação abrigada no térreo ou subsolo S3
  - Transformadores a seco (evitar óleo mineral em área agrícola)
  - Tensão de entrada: 13.8 kV (média tensão)
  - Tensão de distribuição interna: 380/220V (trifásico)
- **Quadros gerais de distribuição (QGDs):** 1 por zona
- **Gerador de emergência:** Diesel, 500 kVA, com partida automática (20 seg)
  - Atende: elevadores, bombas contra incêndio, câmaras frias, aeração aquacultura, iluminação de emergência
- **No-breaks (UPS):** Para sala de automação/IA — 30 kVA, autonomia 30 min
- **Barramento de energia:** BUSWAY vertical pelo núcleo central, com derivações por andar

### 1.4 Armazenamento de Energia
- **Baterias de Lítio-Ferro-Fosfato (LFP):** 500 kWh de capacidade
- Função: peak shaving (redução de pico de demanda) + armazenamento solar diurno para uso noturno dos LEDs
- Localização: Subsolo S3, sala climatizada

### 1.5 Conformidade Normativa
- ABNT NBR 5410 — Instalações elétricas de baixa tensão
- ABNT NBR 14039 — Instalações elétricas de média tensão
- ABNT NBR 5419 — Proteção contra descargas atmosféricas (SPDA)
- NR-10 — Segurança em instalações elétricas

---

## 2. SISTEMA HIDRÁULICO E GESTÃO DE ÁGUA

### 2.1 Balanço Hídrico Diário

```
ENTRADAS                           SAÍDAS
────────                           ──────
Captação Pluvial:   ~8.000 L/dia*  Irrigação (hidro/aero): 20.000 L/dia
Condensação HVAC:   ~3.000 L/dia   Pecuária (bebida):     15.000 L/dia
Rede Municipal:     ~5.000 L/dia   Aquacultura (repos.):   5.000 L/dia
Recirculação:      ~34.000 L/dia   Processamento/Limpeza: 10.000 L/dia
────────                           ──────
TOTAL ENTRADA:     ~50.000 L/dia   TOTAL SAÍDA:          ~50.000 L/dia

* Média anual considerando clima tropical (1.200-1.500 mm/ano)
```

**Taxa de Reuso: 95%** — Apenas ~5.000 L/dia de água fresca necessária

### 2.2 Circuitos Hidráulicos Separados

| Circuito | Cor do Tubo | Fonte | Destino | Tratamento |
|----------|-------------|-------|---------|------------|
| **Água Potável** | Azul | Rede municipal | Bebedouros animais, uso humano | Cloração padrão |
| **Água de Irrigação** | Verde | Cisterna + Recirculação | Hidroponia, aeroponia, vasos | Filtragem + UV |
| **Água Aquapônica** | Laranja | Tanques de peixe → biofiltro | Plantas aquapônicas | Biofiltração nitrificante |
| **Água Pluvial** | Cinza | Captação da cobertura | Cisterna S1 | Filtro auto-limpante + UV |
| **Efluente de Dejetos** | Marrom | Canaletas pecuária | Biodigestor S3 | Digestão anaeróbica |
| **Condensado HVAC** | Branco | Unidades de tratamento de ar | Cisterna S1 | Filtro particulado |

### 2.3 Reservatórios

| Reservatório | Capacidade (m³) | Localização | Material |
|-------------|----------------|-------------|----------|
| **Cisterna Inferior (principal)** | 150 | Subsolo S1 | Concreto impermeabilizado |
| **Cisterna de Água Pluvial** | 80 | Subsolo S1 | Concreto impermeabilizado |
| **Reservatório Superior** | 50 | Cobertura técnica | Fibra de vidro ou aço inox |
| **Tanques de Solução Nutritiva** | 20 (4 × 5m³) | Cada andar agrícola | Polietileno (PE) |
| **Tanques Aquacultura** | 2.000 (total) | Subsolo S2 | Concreto + epóxi food-grade |

### 2.4 Tratamento de Efluentes

**Fluxo de Tratamento:**
```
Dejetos Sólidos (pecuária/processamento)
    ↓
Separador Sólido-Líquido (peneira rotativa)
    ↓
┌──────────────────┐    ┌──────────────────┐
│ FRAÇÃO SÓLIDA    │    │ FRAÇÃO LÍQUIDA   │
│ → Biodigestor    │    │ → Biodigestor    │
│ → Biogás (CH₄)  │    │ → Efluente       │
│ → Fertilizante   │    │   digerido       │
│   sólido (NPK)  │    │ → Diluição       │
└──────────────────┘    │ → Fertirrigação  │
                        └──────────────────┘
```

### 2.5 Conformidade Normativa
- ABNT NBR 5626 — Sistemas prediais de água fria e água quente
- ABNT NBR 10844 — Instalações prediais de águas pluviais
- ABNT NBR 8160 — Sistemas prediais de esgoto sanitário
- ABNT NBR 13969 — Tanques sépticos e tratamento de efluentes
- CONAMA 357/430 — Padrões de qualidade de água e lançamento de efluentes

---

## 3. SISTEMA DE CLIMATIZAÇÃO (HVAC)

### 3.1 Filosofia de Projeto — O Ciclo Ouroboros do Ar

O sistema HVAC é a **corrente sanguínea** da Torre Matrioska. Ele opera sob o princípio do ciclo fechado:

```
ANIMAIS (Zona A+B)          PLANTAS (Zona C)
produzem CO₂ + Calor   →   absorvem CO₂, produzem O₂
     ↑                           ↓
     └───── O₂ + Ar fresco ──────┘
```

### 3.2 Condições de Projeto por Zona

| Zona | Temperatura (°C) | Umidade Relativa (%) | CO₂ (ppm) | Trocas de Ar/hora |
|------|------------------|---------------------|-----------|-------------------|
| **S — Aquacultura** | 24-28 | 60-80 | Ambiente | 4-6 |
| **A — Suínos** | 18-24 | 50-70 | < 3.000 | 8-12 |
| **A — Bovinos** | 15-25 | 40-70 | < 3.000 | 6-10 |
| **B — Aves** | 18-24 | 50-70 | < 3.000 | 6-8 |
| **C — Folhosas** | 18-22 | 65-75 | 800-1.200 | 4-6 |
| **C — Frutos** | 22-28 | 60-70 | 800-1.200 | 4-6 |
| **C — Árvores** | 20-30 | 50-70 | 800-1.200 | 3-5 |
| **D — Escritórios** | 22-24 | 40-60 | < 1.000 | 6-8 |

### 3.3 Equipamentos Principais

| Equipamento | Quantidade | Capacidade | Localização |
|-------------|-----------|-----------|-------------|
| **Chiller centrífugo** | 2 (1 reserva) | 300 TR cada | Cobertura técnica |
| **Torre de resfriamento** | 2 | 400 TR cada | Cobertura |
| **UTAs (Unidades de Tratamento de Ar)** | 8-10 | 10.000-30.000 m³/h cada | 1 por zona funcional |
| **Exaustores axiais** | 20+ | 5.000-10.000 m³/h | Zonas de pecuária |
| **Filtros de carvão ativado** | 10+ | — | Saída de ar das zonas animais |
| **Filtros HEPA** | 6+ | — | Entrada de ar nas zonas animais (biossegurança) |
| **Desumidificadores** | 15+ | Variável | Zonas agrícolas |
| **Recuperadores de calor** | 4 | — | Cruzamentos de dutos zona A↔C |

### 3.4 Heat Recovery (Recuperação de Calor)

| Fonte de Calor | Destino | Economia |
|---------------|---------|----------|
| LEDs agrícolas (~60% da energia vira calor) | Aquecimento tanques de peixes (inverno) | ~200 kW térmicos |
| Motor CHP do biodigestor | Aquecimento de água para limpeza | ~120 kW térmicos |
| Calor metabólico dos animais | Pré-aquecimento do ar de ventilação | ~50 kW térmicos |
| Condensação da desumidificação | Água de irrigação (recuperação) | ~3.000 L/dia |

### 3.5 Distribuição de Dutos

- **Dutos principais verticais:** Shafts no núcleo central, seção retangular em aço galvanizado
- **Dutos horizontais:** Distribuição por forro técnico ou sob-laje (nas zonas sem forro)
- **Dampers motorizados:** Controle zona a zona, integrados ao BMS (Building Management System)
- **Pressurização de escadarias:** Ventiladores de insuflamento para escadarias de emergência

### 3.6 Conformidade Normativa
- ABNT NBR 16401 — Instalações de ar-condicionado — Sistemas centrais e unitários
- ABNT NBR 16501 — Sistemas de refrigeração (segurança)
- NR-15 — Atividades e operações insalubres (limites de exposição a NH₃)
- ASHRAE 62.1 — Ventilation for Acceptable Indoor Air Quality

---

## 4. SISTEMA DE COMBATE A INCÊNDIO

### 4.1 Classificação de Risco
- **Zonas A+B (Pecuária):** Risco Médio — Material orgânico combustível (cama, ração, madeira)
- **Zona C (Agricultura):** Risco Leve — Ambiente úmido, materiais não combustíveis
- **Zona S (Biodigestor):** Risco Alto — Presença de biogás (metano CH₄)
- **Zona D (Comercial):** Risco Leve

### 4.2 Sistemas

| Sistema | Abrangência | Especificação |
|---------|------------|---------------|
| **Sprinklers automáticos** | Todo o edifício | ABNT NBR 10897, espaçamento máx. 12 m² por bico |
| **Hidrantes de parede** | 1 a cada 30m (caminhamento) | Mangueira de 30m + esguicho regulável |
| **Extintores** | 1 a cada 500 m² ou 20m de caminhamento | CO₂ (elétricos), PQS (orgânicos), Água (gerais) |
| **Detecção e Alarme** | Todo o edifício | Sistema endereçável com detectores ópticos + térmicos |
| **Exaustão de Fumaça** | Escadarias, subsolos | Ventilação mecânica de emergência |
| **SPDA (Para-raios)** | Cobertura | ABNT NBR 5419, gaiola de Faraday |
| **Detecção de Gás (CH₄)** | Subsolo S3 (biodigestor) | Detectores catalíticos + alarme sonoro/visual |

### 4.3 Reserva de Incêndio
- Volume: 60.000 L (60 m³) — Integrado à cisterna inferior S1
- Bomba de incêndio: Diesel, partida automática, 500 GPM @ 100 PSI
- Bomba Jockey: Manutenção de pressão na rede de hidrantes

---

## 5. SISTEMA DE AUTOMAÇÃO PREDIAL (BMS)

### 5.1 Arquitetura do Sistema

```
┌─────────────────────────────────────────────────┐
│           CENTRO DE COMANDO (Andar 26)          │
│  ┌─────────┐  ┌──────────┐  ┌───────────────┐  │
│  │ HMI/SCADA│  │ Servidor │  │ Dashboard Web │  │
│  │ (local) │  │   IA/ML  │  │  (remoto/app) │  │
│  └────┬────┘  └────┬─────┘  └───────┬───────┘  │
│       └─────────┬──┘                │           │
│                 │                   │           │
│           ┌─────┴──────┐    ┌──────┴──────┐    │
│           │  Rede OT   │    │  Rede IT    │    │
│           │ (Profinet/  │    │ (Ethernet/  │    │
│           │  Modbus)    │    │  Wi-Fi)     │    │
│           └─────┬──────┘    └─────────────┘    │
└─────────────────┼──────────────────────────────┘
                  │
    ┌─────────────┼─────────────────────┐
    │             │                     │
┌───┴───┐  ┌─────┴─────┐  ┌───────────┴───────┐
│ CLPs   │  │ Sensores  │  │ Atuadores         │
│ por    │  │ IoT       │  │ (Válvulas, Bombas,│
│ Zona   │  │ (LoRa/    │  │  Dampers, LEDs,   │
│        │  │  Zigbee)  │  │  Alimentadores)   │
└────────┘  └───────────┘  └───────────────────┘
```

### 5.2 Funcionalidades da IA

| Módulo | Função | Inputs | Outputs |
|--------|--------|--------|---------|
| **Climate Engine** | Manter T/UR/CO₂ ótimos por zona | Sensores ambientais | Comandos HVAC |
| **Fertigation AI** | Dosar nutrientes automaticamente | pH, EC, temperatura | Bombas dosadoras |
| **Animal Watch** | Monitorar saúde animal por visão computacional | Câmeras HD | Alertas veterinários |
| **Harvest Predictor** | Prever data ideal de colheita | Dados de crescimento, luz acumulada | Agenda de colheita |
| **Energy Optimizer** | Minimizar custo energético | Preços da rede, geração solar, demanda | Carga dos LEDs, horário de operação |
| **Biodigestor Control** | Otimizar produção de biogás | Temperatura, pH, carga orgânica | Agitação, alimentação, purga |
