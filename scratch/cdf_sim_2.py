import numpy as np
import matplotlib.pyplot as plt

class CDFBubbleNode:
    def __init__(self, level, position, radius, parent=None):
        self.level = level
        self.position = np.array(position, dtype=float)
        self.radius = radius
        self.parent = parent
        self.children = []
        self.is_alive = True
        
        self.gamma = 0.045
        self.pressure = (4 * self.gamma) / self.radius if self.radius > 0 else float('inf')
        self.light_intensity = 1.0 * (0.94 ** self.level)
        
        if self.level <= 2:
            self.time_dilation = 0.0
        elif self.level >= 9:
            self.time_dilation = float('inf')
        else:
            self.time_dilation = 1.0 / (1.0 + (1.0 / self.light_intensity))

    def calculate_laplace_collapse(self):
        if self.radius < 0.1:
            self.is_alive = False
            return "Saturação de Pressão Crítica (Dentro -> Fora)"
        return "Estável"

def generate_multiverse_tree(root, max_level):
    if root.level >= max_level:
        return
    num_children = 2
    for i in range(num_children):
        angle = (i * np.pi) / 2 + (root.level * 0.5)
        new_radius = root.radius * 0.65
        offset = (root.radius + new_radius) * np.array([np.cos(angle), np.sin(angle)])
        new_pos = root.position + offset
        
        child = CDFBubbleNode(level=root.level + 1, position=new_pos, radius=new_radius, parent=root)
        root.children.append(child)
        generate_multiverse_tree(child, max_level)

def trigger_selective_apocalypse(node):
    if not node.is_alive:
        return
    node.is_alive = False
    for child in node.children:
        trigger_selective_apocalypse(child)

if __name__ == "__main__":
    print("🌌 INICIALIZANDO MOTOR COSMOLÓGICO CDF (NÍVEL 5 CRÍTICO)...")
    
    root_bubble = CDFBubbleNode(level=0, position=[0, 0], radius=10.0)
    generate_multiverse_tree(root_bubble, max_level=6)
    
    level_5_nodes = []
    def find_l5(node):
        if node.level == 5:
            level_5_nodes.append(node)
        for c in node.children:
            find_l5(c)
    find_l5(root_bubble)
    
    target_node = level_5_nodes[0]
    print(f"\n📊 STATUS PRÉ-ESTOURO NO NÓDULO ALVO (NÍVEL 5):")
    print(f"├── Pressão de Laplace Ativa: {target_node.pressure:.5f} Pa")
    print(f"├── Intensidade de Luz Restante: {target_node.light_intensity * 100:.2f}%")
    print(f"└── Coeficiente do Fluxo do Tempo: {target_node.time_dilation:.4f}")
    
    print(f"\n💥 DISPARANDO GATILHO: Quebra de Pressão Crítica no Nível 5...")
    trigger_selective_apocalypse(target_node)
    
    parent_node = target_node.parent
    print(f"\n🛡️ AUDITORIA TERMOCINÉTICA PÓS-COLAPSO:")
    print(f"├── Nódulo Nível 5 Estado: {'ATIVO' if target_node.is_alive else 'COLAPSADO'}")
    print(f"└── Bolha-Mãe (Nível 4) Estado: {'INTEGRA' if parent_node.is_alive else 'DESTRUÍDA'}")

    fig, ax = plt.subplots(figsize=(8, 8))
    fig.patch.set_facecolor('black')
    ax.set_facecolor('black')
    
    def plot_tree(node):
        color = 'cyan' if node.is_alive else 'red'
        if node.level == 5:
            color = 'yellow' if node.is_alive else 'darkred'
            
        circle = plt.Circle(node.position, node.radius, color=color, fill=False, alpha=0.5, lw=1.5)
        ax.add_patch(circle)
        
        for child in node.children:
            ax.plot([node.position[0], child.position[0]], [node.position[1], child.position[1]], color='white', alpha=0.2, lw=0.8)
            plot_tree(child)

    plot_tree(root_bubble)
    ax.set_xlim(-25, 25)
    ax.set_ylim(-25, 25)
    ax.set_aspect('equal')
    ax.axis('off')
    plt.title("CDF - Colapso Localizado (Apocalipse Seletivo)", color='white', fontsize=14, pad=20)
    
    # Salvar em vez de mostrar
    output_path = r"C:\Users\bruno\.gemini\antigravity\brain\72dea98b-f4c6-4a31-8c0a-e818a02746d1\cdf_tree.png"
    plt.savefig(output_path, facecolor=fig.get_facecolor(), edgecolor='none', dpi=150)
    print(f"Imagem salva em: {output_path}")
