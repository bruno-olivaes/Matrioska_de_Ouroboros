import numpy as np
import networkx as nx
import matplotlib.pyplot as plt

def generate_ouroboros_network(N, p_intra, p_inter):
    A = np.zeros((N, N))
    groups = {
        '147': [i for i in range(N) if (i % 9 + 1) in [1, 4, 7]],
        '258': [i for i in range(N) if (i % 9 + 1) in [2, 5, 8]],
        '369': [i for i in range(N) if (i % 9 + 1) in [3, 6, 9]]
    }
    
    for g_name, nodes in groups.items():
        for i in nodes:
            for j in nodes:
                if i < j and np.random.rand() < p_intra:
                    A[i, j] = A[j, i] = 1
                    
    for i in groups['369']:
        for j in groups['147'] + groups['258']:
            if np.random.rand() < p_inter:
                A[i, j] = A[j, i] = 1
                
    return nx.from_numpy_array(A)

def targeted_attack(G, fraction_to_remove):
    G_attack = G.copy()
    num_to_remove = int(len(G) * fraction_to_remove)
    
    for _ in range(num_to_remove):
        if len(G_attack) == 0: break
        # Encontra o nó de maior grau
        degrees = dict(G_attack.degree())
        if not degrees: break
        max_node = max(degrees, key=degrees.get)
        G_attack.remove_node(max_node)
        
    # Retorna o tamanho do maior componente conectado como % do tamanho original
    if len(G_attack) == 0: return 0.0
    largest_cc = max(nx.connected_components(G_attack), key=len)
    return len(largest_cc) / len(G)

def random_failure(G, fraction_to_remove):
    G_fail = G.copy()
    num_to_remove = int(len(G) * fraction_to_remove)
    
    nodes_to_remove = np.random.choice(G_fail.nodes(), min(num_to_remove, len(G_fail)), replace=False)
    G_fail.remove_nodes_from(nodes_to_remove)
    
    if len(G_fail) == 0: return 0.0
    largest_cc = max(nx.connected_components(G_fail), key=len)
    return len(largest_cc) / len(G)

def main():
    print("="*60)
    print(" INICIANDO TESTE CEGO: RESILIÊNCIA DE REDES ")
    print("="*60)
    
    N = 300
    
    G_ouro = generate_ouroboros_network(N, p_intra=0.6, p_inter=0.08)
    avg_degree = np.mean([d for n, d in G_ouro.degree()])
    print(f"Topologia Ouroboros. Grau médio: {avg_degree:.2f}")
    
    p_er = avg_degree / (N - 1)
    G_er = nx.erdos_renyi_graph(N, p_er)
    print(f"Topologia Erdos-Renyi. Grau médio: {np.mean([d for n, d in G_er.degree()]):.2f}")
    
    m = int(avg_degree / 2)
    G_sf = nx.barabasi_albert_graph(N, m)
    print(f"Topologia Scale-Free. Grau médio: {np.mean([d for n, d in G_sf.degree()]):.2f}")
    
    fractions = np.linspace(0, 0.9, 10)
    
    ouro_atk = [targeted_attack(G_ouro, f) for f in fractions]
    er_atk = [targeted_attack(G_er, f) for f in fractions]
    sf_atk = [targeted_attack(G_sf, f) for f in fractions]
    
    ouro_fail = [random_failure(G_ouro, f) for f in fractions]
    er_fail = [random_failure(G_er, f) for f in fractions]
    sf_fail = [random_failure(G_sf, f) for f in fractions]
    
    # Calcular Área sob a curva (Robustez Integral)
    auc_atk_ouro = np.trapezoid(ouro_atk, fractions)
    auc_atk_er = np.trapezoid(er_atk, fractions)
    auc_atk_sf = np.trapezoid(sf_atk, fractions)
    
    print("\n[ Robustez contra Ataques Direcionados (Hubs) ]")
    print(f"Área sob a curva Ouroboros: {auc_atk_ouro:.4f}")
    print(f"Área sob a curva Erdos-Renyi: {auc_atk_er:.4f}")
    print(f"Área sob a curva Scale-Free: {auc_atk_sf:.4f}")
    
    print("\nVeredicto:")
    if auc_atk_ouro > auc_atk_er and auc_atk_ouro > auc_atk_sf:
        print("FORTE CORRELAÇÃO: A topologia Ouroboros protege estruturalmente a rede contra ataques direcionados melhor que as redes padrão!")
    else:
        print("A topologia Ouroboros não oferece vantagem estrutural clara em resiliência computacional contra as outras redes.")

if __name__ == "__main__":
    main()
