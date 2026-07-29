# Dossiê de Teste Cego: Entrainment Neural Binaural (Neurociência)
**Status:** 🔴 Hipótese Refutada / Modelo Inconclusivo

## 1. Hipótese (O que a Ouroboros prevê)
A hipótese testada foi se o cérebro (modelado por um oscilador não-linear de FitzHugh-Nagumo) atingiria uma sincronização (entrainment) mais perfeita quando estimulado por batimentos binaurais cujas frequências de diferença fossem derivadas da Linhagem de Equilíbrio (3, 6, 9 Hz), em comparação com as Correntes Caóticas (1, 4, 7 Hz ou 2, 5, 8 Hz).

## 2. Método (O teste cego)
Um oscilador de FitzHugh-Nagumo foi forçado por um sinal externo correspondente a um batimento binaural: $I_{ext} = A (\sin(2\pi f_1 t) + \sin(2\pi f_2 t))$. A frequência base $f_1$ foi fixada em 40 Hz (Gama). $f_2$ foi variado para gerar diferenças de 1 a 9 Hz.
Para medir a qualidade do *entrainment* (sincronização de fase), calculou-se a variância dos Intervalos Inter-Spike (ISI). Quanto menor a variância, mais cristalino e estável é o ritmo neural induzido.

## 3. Código
[neuro_binaural_mod9.py](file:///c:/Users/bruno/OneDrive/Desktop/Matrioska%20de%20oroboros/2_Scripts_e_Simulacoes/neuro_binaural_mod9.py)

## 4. Resultado
A simulação demonstrou que a variância do ISI foi idêntica e nula ($0.000000$) para todas as frequências testadas. O oscilador travou perfeitamente no estímulo externo, independentemente da frequência de diferença pertencer ao grupo 1-4-7, 2-5-8 ou 3-6-9.

## 5. Veredicto (Honesto)
Não houve vantagem geométrica especial observada na sincronização (entrainment) do modelo FitzHugh-Nagumo por frequências de diferença de 3, 6 ou 9 Hz. Do ponto de vista de osciladores acoplados, um batimento de 3 Hz funciona como um metrônomo regular assim como um de 4 Hz. A biologia do relaxamento profundo do cérebro em frequências Theta e Delta parece depender puramente do número de disparos por segundo absolutos (desaceleração geral), e não da numerologia de base 9 da frequência de modulação.
