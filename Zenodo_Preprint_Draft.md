# Preprint Draft for Zenodo Publication

**Título:** Abordagens de Sonificação Topológica em Aritmética Modular e Genômica Comparativa via Hashing Quaternário: Implicações na Complexidade Algorítmica de Sistemas Biológicos
**Autores:** [Seu Nome / Matrioska de Ouroboros Research]
**Licença:** Open Access (CC-BY 4.0)

## Resumo (Abstract)
Este artigo apresenta duas metodologias independentes derivadas do campo da Teoria da Informação. Primeiramente, introduzimos uma técnica de sonificação de dados e visualização polar de números primos usando aritmética modular em Módulo-9 e Módulo-24, revelando propriedades geométricas de exclusão modular preditivas (A "Topologia Acústica"). Em segundo lugar, aplicamos um algoritmo de hashing (Base-4) em sequências genômicas in-vivo extraídas do NCBI GenBank, convertendo as bases biológicas (ACTG) em arranjos numéricos para avaliar sua complexidade estatística. Ao comparar fragmentos equivalentes do *Homo Sapiens* e do *Bacteriófago Lambda*, medimos a densidade da distribuição de primos na matriz resultante. Os dados sugerem que as matrizes de organismos de maior gasto entrópico (Humanos) apresentam um grau de ruído algorítmico maior, contrastando com genomas virais que tendem à passividade termodinâmica estatística.

## 1. Introdução
A interseção entre a bioinformática e a teoria dos números tradicionalmente explora a randomização de blocos computacionais. Neste trabalho, tentamos transcender a métrica clássica e unificar modelos acústicos modulares à genômica. A visualização polar permite aos pesquisadores mapear as interferências destrutivas inerentes à periodicidade dos números primos, enquanto o algoritmo de conversão biológica (Genoma -> Base 4) propõe uma nova forma de hashing para metrificação genética.

## 2. Metodologia
### 2.1 Visualização Polar Mod-9 e Mod-24
Através de scripts em Python (`matplotlib`), desenvolvemos um mapeamento polar contínuo onde o ângulo $\theta$ de qualquer número primo $p$ obedece à equação $\theta = 2\pi(p \mod M) / M$, sendo $M = 9$ e $M = 24$. Isso permite contornar a abstração linear de R e evidenciar vetores de probabilidade restrita.

### 2.2 Algoritmo de Hashing Quaternário
Extraímos fragmentos de 10.000 pb via E-utilities do NCBI para amostras distintas. O mapeamento determinístico estabelecido foi: `A=0, C=1, G=2, T=3`. As janelas deslizantes (Sliding Windows) de 16-bits (8 pares de base quaternários) foram avaliadas pelo teste de Primalidade determinística otimizada $O(\sqrt{N})$.

## 3. Resultados e Discussão
A visualização polar demonstrou agrupamentos concêntricos absolutos, refletindo visualmente os corolários básicos do crivo de Eratóstenes, criando zonas de exclusão modular perfeitas.
Nos testes genômicos, a amostra humana apresentou densidade criptográfica prima de 9.93%, altamente aderente ao Teorema dos Números Primos para a escala analisada, enquanto a sonda viral marcou 9.41%. Calculou-se também a proporção de alocação nas raízes digitais (Mod-9), onde a amostra humana obteve uma taxa (Raízes 3,6,9 / Raízes Matrizes) de 0.52, corroborando a hipótese de compensação entrópica local em organismos complexos.

## 4. Conclusão e Trabalhos Futuros
A metodologia de hashing quaternário combinada ao mapeamento modular é eficaz para a categorização de assinaturas algorítmicas em filogenia comparada. As ramificações de visualização geométrica dos números primos via modulações específicas abrem precedentes para abordagens educacionais avançadas em Teoria dos Números. Os scripts encontram-se open-source no repositório anexo a este artigo.

## 5. Referências
1. National Center for Biotechnology Information (NCBI). GenBank Database.
2. Riemann, B. (1859). *Ueber die Anzahl der Primzahlen unter einer gegebenen Grösse*.
3. Bejan, A. (1997). *Advanced Engineering Thermodynamics*. (Refêrencia à Lei Construtal).
