import os
import time
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')

# Tenta importar o tradutor, se não existir, instala automaticamente
try:
    from deep_translator import GoogleTranslator
except ImportError:
    print(">>> Instalando a biblioteca neural 'deep-translator'...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "deep-translator"])
    from deep_translator import GoogleTranslator

# Configuração de Caminhos
ARQUIVO_ORIGEM = r"3_Livros_e_PDFs\abismo_processado.md"
ARQUIVO_DESTINO = r"The_Smile_of_the_Abyss.md"

if not os.path.exists(ARQUIVO_ORIGEM):
    print(f"[ERRO] O arquivo base não foi encontrado: {ARQUIVO_ORIGEM}")
    print("Certifique-se de estar rodando este script da pasta raiz 'Matrioska de oroboros'.")
    sys.exit(1)

print(f"=== INICIANDO TRADUÇÃO DO LIVRO PARA O KDP ===")
print(f"[>] Lendo o arquivo: {ARQUIVO_ORIGEM}")

with open(ARQUIVO_ORIGEM, "r", encoding="utf-8") as f:
    linhas = f.readlines()

total_linhas = len(linhas)
print(f"[>] Total de linhas para processar: {total_linhas}")

# Inicializando o motor de tradução (PT -> EN)
translator = GoogleTranslator(source='pt', target='en')

print("[>] Criando o arquivo final...")

with open(ARQUIVO_DESTINO, "w", encoding="utf-8") as f_out:
    for i, linha in enumerate(linhas):
        linha = linha.strip()
        
        # Se a linha for vazia ou for apenas uma separação (---), mantém sem gastar a API
        if not linha:
            f_out.write("\n")
            continue
        if linha.startswith("---") or linha.startswith("==="):
            f_out.write(f"{linha}\n")
            continue

        try:
            # Traduz a linha respeitando a formatação markdown (ex: # Capítulo 1)
            traducao = translator.translate(linha)
            f_out.write(f"{traducao}\n")
            
            # Printa o progresso a cada 10 linhas
            if i % 10 == 0:
                print(f"[Progresso] Traduzindo: {i}/{total_linhas} ({(i/total_linhas)*100:.1f}%)")
                
            # Um micro-delay para não tomar bloqueio (Rate Limit) do servidor do Google
            time.sleep(0.3)
            
        except Exception as e:
            print(f"[AVISO] Erro na linha {i}. Salvando linha original por seguranca.")
            f_out.write(f"{linha}\n")
            time.sleep(2) # Delay extra se houver erro para o servidor respirar

print("==================================================")
print(f"[SUCESSO] O livro internacional foi gerado e salvo como:")
print(f"[+] {ARQUIVO_DESTINO}")
print("==================================================")
print("Você já pode abrir este arquivo e submetê-lo na Amazon KDP!")
