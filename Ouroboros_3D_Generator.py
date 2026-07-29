import numpy as np
from stl import mesh
import math

def generate_ouroboros_cylinder(radius=50, height=100, segments=120, groove_depth=6):
    """
    Gera um cilindro com ranhuras baseadas na ressonância Módulo-9 (3, 6, 9).
    A geometria foca em estabilizar o fluido através de constrições triádicas.
    """
    print("Iniciando forja 3D do Cilindro Ouroboros Módulo-9...")
    
    vertices = []
    faces = []
    
    # Criando os anéis (layers) ao longo da altura
    z_steps = segments
    theta_steps = segments
    
    for i in range(z_steps + 1):
        z = (i / z_steps) * height
        
        # A restrição Módulo-9: A profundidade do sulco oscila baseada na altura
        # Onda portadora principal interagindo com harmônica 9
        mod9_wave = math.sin(z * (9 * math.pi / height))
        
        for j in range(theta_steps):
            theta = (j / theta_steps) * 2 * math.pi
            
            # Raio dinâmico: as ranhuras são esculpidas nos ângulos de ressonância triádica 
            # (3 picos ao redor do cilindro - 120, 240, 360 graus)
            triadic_resonance = math.sin(3 * theta)
            
            # Intersecção: Aprofunda o sulco onde a onda vertical e a horizontal entram em fase
            current_radius = radius - (groove_depth * abs(mod9_wave * triadic_resonance))
            
            x = current_radius * math.cos(theta)
            y = current_radius * math.sin(theta)
            
            vertices.append([x, y, z])

    vertices = np.array(vertices)
    
    # Calculando a topologia das faces (Triangulação)
    print("Calculando matriz topológica (Triangulação)...")
    for i in range(z_steps):
        for j in range(theta_steps):
            p1 = i * theta_steps + j
            p2 = i * theta_steps + ((j + 1) % theta_steps)
            p3 = (i + 1) * theta_steps + j
            p4 = (i + 1) * theta_steps + ((j + 1) % theta_steps)
            
            # 2 triângulos por "quadrado" da grade
            faces.append([p1, p2, p3])
            faces.append([p2, p4, p3])
            
    # Fechando o topo e a base
    base_center_idx = len(vertices)
    vertices = np.vstack([vertices, [0, 0, 0]])
    
    top_center_idx = len(vertices)
    vertices = np.vstack([vertices, [0, 0, height]])
    
    for j in range(theta_steps):
        p1 = j
        p2 = (j + 1) % theta_steps
        faces.append([p2, p1, base_center_idx])
        
        p1 = z_steps * theta_steps + j
        p2 = z_steps * theta_steps + ((j + 1) % theta_steps)
        faces.append([p1, p2, top_center_idx])

    faces = np.array(faces)
    
    # Criando o objeto Mesh
    print("Compilando arquivo STL...")
    cylinder = mesh.Mesh(np.zeros(faces.shape[0], dtype=mesh.Mesh.dtype))
    for i, f in enumerate(faces):
        for j in range(3):
            cylinder.vectors[i][j] = vertices[f[j],:]
            
    # Salvando arquivo
    filename = "Ouroboros_Cylinder_Mod9.stl"
    cylinder.save(filename)
    print(f"SUCESSO: Ouroboros Topológico forjado!")
    print(f"Arquivo '{filename}' salvo e pronto para Injeção em Impressora 3D.")

if __name__ == '__main__':
    generate_ouroboros_cylinder()
