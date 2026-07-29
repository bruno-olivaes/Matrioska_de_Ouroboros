def digital_root(n):
    if n == 0:
        return 9
    return (n - 1) % 9 + 1

def check_periodicity(sequence_generator, max_length=1000):
    seq = []
    dr_seq = []
    for val in sequence_generator(max_length):
        seq.append(val)
        dr_seq.append(digital_root(val))
    
    # Encontrar período da sequência de raízes digitais
    for period in range(1, max_length // 2):
        is_periodic = True
        # Verifica se o padrão se repete
        for i in range(period, len(dr_seq)):
            if dr_seq[i] != dr_seq[i % period]:
                is_periodic = False
                break
        if is_periodic:
            return period, dr_seq[:period]
            
    return None, None

def fibonacci(n):
    a, b = 0, 1
    yield a
    yield b
    for _ in range(2, n):
        a, b = b, a + b
        yield b

def lucas(n):
    a, b = 2, 1
    yield a
    yield b
    for _ in range(2, n):
        a, b = b, a + b
        yield b

def tribonacci(n):
    a, b, c = 0, 0, 1
    yield a
    yield b
    yield c
    for _ in range(3, n):
        a, b, c = b, c, a + b + c
        yield c

def pell(n):
    a, b = 0, 1
    yield a
    yield b
    for _ in range(2, n):
        a, b = b, 2 * b + a
        yield b

def main():
    print("="*60)
    print(" INICIANDO TESTE MATEMÁTICO: PERÍODOS MOD 9 ")
    print("="*60)
    
    sequences = {
        "Fibonacci": fibonacci,
        "Lucas": lucas,
        "Tribonacci": tribonacci,
        "Pell": pell
    }
    
    results = {}
    for name, gen in sequences.items():
        period, pattern = check_periodicity(gen, 500)
        results[name] = period
        print(f"\nSequência: {name}")
        if period:
            print(f"  Período Mod 9: {period}")
            if period <= 30:
                print(f"  Padrão: {pattern}")
        else:
            print("  Sem período detectado (ou período > 250).")
            
    print("\nVeredicto:")
    fib_p = results["Fibonacci"]
    luc_p = results["Lucas"]
    
    if fib_p == 24 and luc_p == 24:
        print("Toda sequência de tipo Fibonacci (mesma recursão A_n = A_{n-1} + A_{n-2}) parece ter período 24 no Mod 9, independentemente das condições iniciais (Lucas também tem 24).")
        print("Isso é um teorema provado na teoria dos números (O período de Pisano para n=9 é 24).")
        print("O número 24 NÃO é uma mágica biológica única do DNA na sequência de Fibonacci; é uma propriedade algébrica rigorosa do anel de inteiros módulo 9 para qualquer sequência de segunda ordem.")
    else:
        print("Fibonacci possui uma propriedade única.")

if __name__ == "__main__":
    main()
