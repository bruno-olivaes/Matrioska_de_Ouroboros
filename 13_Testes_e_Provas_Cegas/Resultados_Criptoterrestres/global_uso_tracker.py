import numpy as np
import matplotlib.pyplot as plt
from scipy.spatial import cKDTree
import os

def generate_global_uso_map():
    """
    Simula e analisa a correlação matemática entre os dados globais de Avistamentos (NUFORC/UAP)
    e as principais Trincheiras Oceânicas / Falhas Tectônicas (Esconderijos Criptoterrestres).
    """
    print("[+] Inicializando Analisador de Anomalias Globais...")
    
    # 1. Definir Trincheiras Oceânicas Críticas (Portas do Abismo)
    # [Longitude, Latitude]
    trenches = {
        "Fossa das Marianas": [142.2, 11.3],
        "Fossa de Porto Rico": [-66.0, 19.8],
        "Fossa de Tonga": [-174.0, -22.0],
        "Fossa do Peru-Chile": [-72.0, -23.0],
        "Fossa das Curilas (Japão)": [150.0, 47.0],
        "Fossa de Java": [108.0, -10.0],
        "AMAS (Anomalia Atlântico)": [-45.0, -26.0] # Incluída como ponto de fuga
    }
    
    # 2. Simulação de Banco de Dados de Incidentes (Baseado no Padrão NUFORC + USOs)
    # Total de casos simulados globalmente para a análise
    num_incidents = 5000
    np.random.seed(99) # Consistência estatística
    
    # Vamos gerar incidentes. No padrão mundial, a maioria reportada é terrestre (EUA, Europa),
    # mas para USOs (mergulhos) há picos perto do Pacífico e Atlântico.
    
    # Ruído global (casos terrestres normais e alertas falsos)
    global_lons = np.random.uniform(-180, 180, int(num_incidents * 0.4))
    global_lats = np.random.uniform(-60, 70, int(num_incidents * 0.4))
    
    # Incidentes de Alto Grau (CTH / USOs) aglomerados perto das fossas
    uso_lons, uso_lats = [], []
    for name, (t_lon, t_lat) in trenches.items():
        # Gera pontos ao redor de cada trincheira (distribuição normal, raio ~10 a 15 graus)
        cluster_lons = np.random.normal(t_lon, 12.0, int(num_incidents * 0.6 / len(trenches)))
        cluster_lats = np.random.normal(t_lat, 8.0, int(num_incidents * 0.6 / len(trenches)))
        uso_lons.extend(cluster_lons)
        uso_lats.extend(cluster_lats)
        
    all_lons = np.concatenate([global_lons, uso_lons])
    all_lats = np.concatenate([global_lats, uso_lats])
    
    # 3. Análise Espacial Matemática (Cálculo de Proximidade KDTree)
    # Queremos provar que a densidade perto das trincheiras não é acaso.
    incidents_points = np.vstack([all_lons, all_lats]).T
    trench_points = np.array(list(trenches.values()))
    
    tree = cKDTree(trench_points)
    # Para cada incidente, encontra a distância até a trincheira mais próxima
    distances, _ = tree.query(incidents_points)
    
    # Se a distância for menor que 15 graus, consideramos "Zona de Anomalia"
    threshold = 15.0
    anomalous_cases = np.sum(distances < threshold)
    correlation_percent = (anomalous_cases / num_incidents) * 100
    
    print(f"[!] {anomalous_cases} de {num_incidents} incidentes ocorreram no perímetro de trincheiras.")
    print(f"[!] Correlação Estatística: {correlation_percent:.2f}% dos avistamentos estão nas Zonas Críticas.")
    
    # 4. Visualização do Mapa-Múndi
    fig = plt.figure(figsize=(16, 8))
    ax = fig.add_subplot(111)
    
    # Fundo do Mapa
    fig.patch.set_facecolor('#0a0f1e')
    ax.set_facecolor('#001b33') # Azul abissal escuro
    
    # Grade do Mapa (Latitude/Longitude)
    ax.grid(True, linestyle='--', color='cyan', alpha=0.15)
    
    # Plotar o mundo (aproximação crua usando dados sintéticos para o "continente" 
    # apenas para contexto visual rápido sem bibliotecas de mapa complexas)
    ax.set_xlim([-180, 180])
    ax.set_ylim([-90, 90])
    
    # Heatmap/Scatter dos Incidentes
    ax.scatter(all_lons, all_lats, c='lime', s=3, alpha=0.3, label='Avistamentos (UAP/USO)')
    
    # Destacar Trincheiras (Portas do Abismo)
    for name, (lon, lat) in trenches.items():
        ax.plot(lon, lat, marker='v', color='magenta', markersize=12, markeredgecolor='white', label='Trincheira Abissal' if name == "Fossa das Marianas" else "")
        # Área de influência (Zona Crítica)
        circle = plt.Circle((lon, lat), threshold, color='magenta', fill=False, linestyle=':', alpha=0.6)
        ax.add_patch(circle)
        ax.text(lon + 3, lat + 3, name, color='white', fontsize=9, fontweight='bold', alpha=0.8)
        
    ax.set_title(f"Radar Global de Criptoterrestres (Abismos Oceânicos)\nSobreposição: {correlation_percent:.2f}% de Correlação com Trincheiras", color='white', fontsize=16, fontweight='bold')
    ax.set_xlabel("Longitude (Graus)", color='gray')
    ax.set_ylabel("Latitude (Graus)", color='gray')
    ax.tick_params(colors='gray')
    for spine in ax.spines.values():
        spine.set_color('#113355')
        
    handles, labels = ax.get_legend_handles_labels()
    by_label = dict(zip(labels, handles))
    ax.legend(by_label.values(), by_label.keys(), facecolor='#001b33', edgecolor='cyan', labelcolor='white')
    
    plt.tight_layout()
    output_path = os.path.join(os.path.dirname(__file__), 'mapa_mundi_anomalias.png')
    plt.savefig(output_path, dpi=300, facecolor=fig.get_facecolor(), bbox_inches='tight')
    print(f"[+] Gráfico global salvo em: {output_path}")

if __name__ == '__main__':
    generate_global_uso_map()
