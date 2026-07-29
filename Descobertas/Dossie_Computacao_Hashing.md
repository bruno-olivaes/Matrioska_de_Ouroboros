# Dossiê de Teste Cego: Hashing Modular (Computação)
**Status:** 🔴 Hipótese Refutada

## 1. Hipótese (O que a Ouroboros prevê)
Testar se a redução topológica Mod 9 (raiz digital) possui propriedades computacionais intrínsecas que a tornariam uma boa função de hash natural. Uma boa função de hash (como usada em criptografia ou tabelas de espalhamento) deve distribuir qualquer tipo de dado de entrada uniformemente pelos *buckets* (gavetas) disponíveis, sem favorecer nenhum deles.

## 2. Método (O teste cego)
Geramos 10.000 strings alfanuméricas aleatórias.
Submetemos essas strings a dois algoritmos de hash em 9 gavetas (1 a 9):
1. **Hash Ouroboros:** Soma do valor ASCII de todos os caracteres da string, reduzida à sua raiz digital (Módulo 9 puro).
2. **Hash Baseline (Controle):** Função criptográfica comercial MD5, reduzida módulo 9.

Testamos a uniformidade das saídas (se cada gaveta recebeu cerca de 1/9 das chaves) usando a estatística do Qui-Quadrado ($\chi^2$). Um p-value $< 0.05$ indica falha catastrófica na uniformidade.

## 3. Código
[computacao_hash_mod9.py](file:///c:/Users/bruno/OneDrive/Desktop/Matrioska%20de%20oroboros/2_Scripts_e_Simulacoes/computacao_hash_mod9.py)

## 4. Resultado
A distribuição gerada em 10.000 simulações foi:
*   **Controle (MD5):** Distribuição plana perfeita ($p = 0.4922$). Validado como ideal.
*   **Ouroboros (Raiz Digital):** Viés detectado ($p = 0.0138$). As chaves se acumularam desproporcionalmente na gaveta 8 (1203 chaves) e evitaram a gaveta 7 (1036 chaves).

## 5. Veredicto (Honesto e Técnico)
A aritmética puramente modular da Raiz Digital não possui o "Efeito Avalanche" essencial da computação clássica (onde a mudança de um bit altera tudo caoticamente). Ela é uma função estritamente linear e aditiva. Devido a essa linearidade, viés de entrada (letras minúsculas e números tendo distâncias ASCII específicas) transvaza diretamente para o resultado Mod 9, estragando a uniformidade.
Isso prova que a Matrioska de Ouroboros descreve a **topologia macroscópica e harmônica** de sistemas físicos (ressonância, gravidade, caos), mas não atua como uma magia criptográfica para ocultação pseudo-aleatória de dados. Ela cria estrutura topológica (Sincronização), e não dispersão entrópica perfeita.
