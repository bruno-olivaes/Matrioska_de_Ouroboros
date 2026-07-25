import urllib.request
import math

def is_prime(n):
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

def digital_root(n):
    if n == 0:
        return 0
    return 1 + (n - 1) % 9

def fetch_dna():
    print("[+] Conectando ao Banco de Dados NCBI GenBank (USA)...")
    # Buscando uma região aleatória do Cromossomo 1 (10.000 bases)
    url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=NC_000001.11&seq_start=150000&seq_stop=160000&rettype=fasta&retmode=text"
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        response = urllib.request.urlopen(req, timeout=10)
        fasta_data = response.read().decode('utf-8')
        lines = fasta_data.split('\n')
        seq = ''.join([line for line in lines if not line.startswith('>')])
        seq = seq.replace('N', '').upper()
        return seq
    except Exception as e:
        print(f"Erro ao baixar da NCBI: {e}")
        print("Usando DNA sintético/reserva para o teste...")
        # A synthetic random DNA string if network fails
        import random
        random.seed(42)
        return ''.join(random.choices(['A', 'C', 'G', 'T'], k=10000))

def translate_to_quaternary(seq):
    # A=0, C=1, G=2, T=3
    mapping = {'A': '0', 'C': '1', 'G': '2', 'T': '3'}
    mapped = []
    for char in seq:
        if char in mapping:
            mapped.append(mapping[char])
    return ''.join(mapped)

def scan_ouroboros(seq_num, window_size=5):
    primes_found = 0
    modulo9_counts = {i: 0 for i in range(1, 10)}
    
    total_windows = len(seq_num) - window_size + 1
    
    print(f"\n[+] Iniciando Escaneamento (Janela Deslizante de {window_size} bases)")
    
    for i in range(total_windows):
        window_str = seq_num[i:i+window_size]
        try:
            val = int(window_str, 4) # Base 4 para Decimal
        except:
            continue
            
        dr = digital_root(val)
        if dr > 0:
            modulo9_counts[dr] += 1
            
        if is_prime(val):
            primes_found += 1
            
    print(f"Total de Fragmentos (Janela {window_size}): {total_windows}")
    print(f"Distribuição de Números Primos: {primes_found} ({(primes_found/total_windows)*100:.2f}%)")
    
    print("\n[+] Distribuição Modular (Mod-9):")
    for i in range(1, 10):
        print(f"Nó {i}: {modulo9_counts[i]} blocos de DNA")
        
    void_nodes = modulo9_counts[3] + modulo9_counts[6] + modulo9_counts[9]
    material_nodes = total_windows - void_nodes
    
    print("\n[!] Análise de Aritmética Modular (Mod-9):")
    print(f"Blocos nos Nós 1,2,4,5,7,8: {material_nodes}")
    print(f"Blocos nos Nós 3,6,9:       {void_nodes}")
    
    if material_nodes > 0:
        ratio = void_nodes / material_nodes
        print(f"Razão (3,6,9) / (1,2,4,5,7,8): {ratio:.4f}")

if __name__ == "__main__":
    print("===================================================")
    print("=== SCANNER DE COMPLEXIDADE GENÔMICA (v1.0) ===")
    print("===================================================")
    dna_seq = fetch_dna()
    print(f"[+] Sequência Extraída: {len(dna_seq)} bases.")
    
    quat_seq = translate_to_quaternary(dna_seq)
    scan_ouroboros(quat_seq, window_size=8) # Janela de 8 letras (Word de 16-bits)
