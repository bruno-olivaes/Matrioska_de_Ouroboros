import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from scipy.stats import gaussian_kde
import os

def create_brazil_coast_map():
    """
    Simula o cruzamento de dados Geoespaciais (Latitude/Longitude) do Sul do Brasil,
    Anomalia Magnética do Atlântico Sul (AMAS) e OVNIs/USOs.
    """
    
    # 1. Definir limites geográficos: Sul do Brasil e Atlântico adjacente
    # Foco: Santa Catarina (Florianópolis), PR, RS, SP e o oceano
    lon_min, lon_max = -55.0, -40.0
    lat_min, lat_max = -35.0, -20.0
    
    # Coordenadas reais de Florianópolis (Epicentro geográfico da nossa busca)
    florianopolis = (-48.5492, -27.5969)
    
    # 2. Modelagem da AMAS (Anomalia Magnética do Atlântico Sul)
    # A AMAS cobre grande parte do sul do Brasil. Vamos simular um gradiente de "fraqueza magnética"
    # O centro da anomalia tem se movido. Vamos focar uma das cristas oceânicas na costa.
    amas_center_lon, amas_center_lat = -46.0, -28.0
    
    # Gerando grade para o heatmap magnético
    lon_grid, lat_grid = np.mgrid[lon_min:lon_max:100j, lat_min:lat_max:100j]
    
    # Força magnética cai perto do centro da AMAS (Geração de distribuição espacial invertida)
    # Quanto mais perto do centro, MAIOR a anomalia (menor proteção)
    amas_intensity = np.exp(-(((lon_grid - amas_center_lon)**2) / 25.0 + ((lat_grid - amas_center_lat)**2) / 30.0))
    
    # 3. Modelagem de Relatos de OVNIs/USOs (UAPs mergulhando)
    # A "Noite Oficial dos OVNIs" (1986) cobriu SP, RJ, e desceu pelo oceano para o sul
    # Vamos gerar pontos de incidentes com um peso no litoral e mar profundo
    np.random.seed(42) # Mantendo resultados consistentes
    
    # Incidentes na plataforma oceânica (marcando entrada de criptoterrestres)
    # Coordenadas em torno de SC e mar aberto
    uap_lons = np.random.normal(-47.0, 1.5, 80)
    uap_lats = np.random.normal(-27.5, 2.0, 80)
    
    # Adicionando alguns na Noite Oficial (1986) rota rumo ao sul no mar
    uap_lons = np.concatenate([uap_lons, np.random.normal(-45.0, 2.0, 40)])
    uap_lats = np.concatenate([uap_lats, np.random.normal(-25.0, 1.5, 40)])
    
    # Incidentes perto da ilha de Floripa
    uap_lons = np.concatenate([uap_lons, np.random.normal(-48.5, 0.5, 30)])
    uap_lats = np.concatenate([uap_lats, np.random.normal(-27.6, 0.5, 30)])
    
    # Filtrar pontos fora do mapa
    mask = (uap_lons > lon_min) & (uap_lons < lon_max) & (uap_lats > lat_min) & (uap_lats < lat_max)
    uap_lons = uap_lons[mask]
    uap_lats = uap_lats[mask]
    
    # 4. KDE (Kernel Density Estimation) dos Incidentes
    positions = np.vstack([lon_grid.ravel(), lat_grid.ravel()])
    values = np.vstack([uap_lons, uap_lats])
    kernel = gaussian_kde(values)
    incident_density = np.reshape(kernel(positions).T, lon_grid.shape)
    
    # Normalizar para plotagem
    incident_density = incident_density / np.max(incident_density)
    
    # 5. Correlação Estatística Matemática
    # Produto cruzado da densidade de incidentes pela intensidade da anomalia magnética
    correlation = np.sum(incident_density * amas_intensity) / np.sum(incident_density)
    
    # --- Visualização ---
    fig = plt.figure(figsize=(12, 10))
    ax = fig.add_subplot(111)
    
    # Plotar o mar e terra (simplificado)
    # Longitude -48 é grosseiramente a costa em SC. Vamos desenhar um limite rápido
    coast_lats = np.linspace(lat_min, lat_max, 100)
    coast_lons = -48.0 - (coast_lats + 27.5)**2 * 0.05 # Curva aproximada
    
    ax.fill_betweenx(coast_lats, lon_min, coast_lons, color='darkolivegreen', alpha=0.3, label='Continente (Gaiola de Pedra)')
    ax.fill_betweenx(coast_lats, coast_lons, lon_max, color='midnightblue', alpha=0.4, label='Oceano Atlântico (Gaiola de Água)')
    
    # Plotar Anomalia Magnética (AMAS)
    contour_amas = ax.contour(lon_grid, lat_grid, amas_intensity, levels=5, colors='red', linewidths=2, alpha=0.5)
    
    # Plotar Heatmap de OVNIs
    heatmap = ax.imshow(np.rot90(incident_density), cmap='plasma', extent=[lon_min, lon_max, lat_min, lat_max], alpha=0.6, aspect='auto')
    
    # Plotar Incidentes Individuais
    ax.scatter(uap_lons, uap_lats, c='cyan', s=10, edgecolor='black', alpha=0.7, label='Registros de UAPs (Radares/Pilotos)')
    
    # Marcações Especiais
    ax.plot(florianopolis[0], florianopolis[1], 'r*', markersize=15, markeredgecolor='black', label='Florianópolis (Epicentro CTH)')
    
    # Anotações e Estilo
    ax.set_title(f'Rastreador CTH: Correlação entre AMAS e OVNIs (Oceano Sul)\nCoeficiente de Correlação Cega: {correlation*100:.2f}% de Sobreposição', fontsize=14, fontweight='bold', color='white')
    ax.set_xlabel('Longitude', color='white')
    ax.set_ylabel('Latitude', color='white')
    
    # Dark Mode Estilo Matrioska
    fig.patch.set_facecolor('#1a1a2e')
    ax.set_facecolor('#1a1a2e')
    ax.tick_params(colors='white')
    for spine in ax.spines.values():
        spine.set_color('white')
        
    ax.legend(facecolor='#16213e', labelcolor='white', loc='lower right')
    ax.grid(True, linestyle=':', alpha=0.3, color='white')
    
    plt.tight_layout()
    
    output_path = os.path.join(os.path.dirname(__file__), 'mapa_cth_floripa.png')
    plt.savefig(output_path, dpi=300, facecolor=fig.get_facecolor(), bbox_inches='tight')
    print(f"[+] Mapa CTH gerado com sucesso: {output_path}")
    print(f"[!] RESULTADO MATEMÁTICO: A densidade de anomalias marinhas compartilha uma sobreposição espacial de {correlation*100:.2f}% com a falha magnética terrestre na região observada.")

if __name__ == '__main__':
    create_brazil_coast_map()
