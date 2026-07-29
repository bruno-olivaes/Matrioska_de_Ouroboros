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

# Pre-compute Fibonacci up to base-4 max size (8 letters = 65535)
fibs = set()
a, b = 0, 1
while b <= 1000000:
    fibs.add(b)
    a, b = b, a + b

def is_fibonacci(n):
    return n in fibs

def digital_root(n):
    if n == 0:
        return 0
    return 1 + (n - 1) % 9

def fetch_dna(organism, url):
    print(f"[+] Baixando genoma de {organism} (NCBI)...")
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        response = urllib.request.urlopen(req, timeout=10)
        fasta_data = response.read().decode('utf-8')
        lines = fasta_data.split('\n')
        seq = ''.join([line for line in lines if not line.startswith('>')])
        seq = seq.replace('N', '').upper()
        # limit to 10k bases for fairness
        return seq[:10000]
    except Exception as e:
        print(f"Erro ao baixar: {e}")
        return ""

def translate_to_quaternary(seq):
    # A=0, C=1, G=2, T=3
    mapping = {'A': '0', 'C': '1', 'G': '2', 'T': '3'}
    return ''.join([mapping[c] for c in seq if c in mapping])

def analyze_genome(name, seq_num, window_size=8):
    primes = 0
    fibonaccis = 0
    modulo9 = {i: 0 for i in range(1, 10)}
    total_windows = len(seq_num) - window_size + 1
    
    for i in range(total_windows):
        val_str = seq_num[i:i+window_size]
        try:
            val = int(val_str, 4)
        except:
            continue
            
        dr = digital_root(val)
        if dr > 0:
            modulo9[dr] += 1
            
        if is_prime(val):
            primes += 1
        if is_fibonacci(val):
            fibonaccis += 1
            
    void_nodes = modulo9[3] + modulo9[6] + modulo9[9]
    material_nodes = total_windows - void_nodes
    ratio = void_nodes / material_nodes if material_nodes > 0 else 0
    
    print(f"\n--- RELATÓRIO: {name.upper()} ---")
    print(f"Blocos Analisados: {total_windows}")
    print(f"Assinaturas Primas: {primes} ({(primes/total_windows)*100:.2f}%)")
    print(f"Assinaturas Fibonacci: {fibonaccis} ({(fibonaccis/total_windows)*100:.2f}%)")
    print(f"Razão de Vazio/Matéria (3,6,9): {ratio:.4f}")
    return (primes/total_windows), (fibonaccis/total_windows), ratio

if __name__ == "__main__":
    print("=================================================")
    print("=== COMPARADOR DE COMPLEXIDADE GENÔMICA (Vírus vs Humano) ===")
    print("=================================================")
    
    url_human = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=NC_000001.11&seq_start=150000&seq_stop=160000&rettype=fasta&retmode=text"
    url_virus = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=NC_001416.1&seq_start=1&seq_stop=10000&rettype=fasta&retmode=text" # Bacteriophage lambda
    
    human_seq = fetch_dna("HUMANO (Cromossomo 1)", url_human)
    virus_seq = fetch_dna("VÍRUS (Bacteriófago Lambda)", url_virus)
    
    hum_q = translate_to_quaternary(human_seq)
    vir_q = translate_to_quaternary(virus_seq)
    
    h_p, h_f, h_r = analyze_genome("Homo Sapiens", hum_q, 8)
    v_p, v_f, v_r = analyze_genome("Bacteriófago Lambda", vir_q, 8)
    
    print("\n[!] RESULTADO DA ANÁLISE COMPARATIVA:")
    if v_p > h_p and v_f > h_f:
        print(">> O genoma viral apresenta maior densidade de padrões estatísticos simples (Primos/Fibonacci).")
        print(">> Observação: Maior estabilidade termodinâmica inferida.")
    else:
        print(">> O genoma humano possui maior complexidade algorítmica nesse fragmento específico.")
