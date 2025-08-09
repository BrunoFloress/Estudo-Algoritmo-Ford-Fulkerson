import networkx as nx
import matplotlib.pyplot as plt
 ##capacidade de cada aresta
original_edges = {
    ('s', 'A'): 8,
    ('s', 'C'): 5,
    ('A', 'B'): 4,
    ('A', 'D'): 5,
    ('B', 'E'): 2,
    ('B', 'F'): 2,
    ('C', 'F'): 4,
    ('D', 'T'): 6,
    ('E', 'T'): 4,
    ('F', 'E'): 3,
    ('F', 'T'): 6,
    ('B', 'C'): 3 
}

# Grafo com capacidades e fluxo inicial 0
G = nx.DiGraph()
for (u, v), cap in original_edges.items():
    G.add_edge(u, v, capacity=cap, flow=0)


dfs_order = {
    ('s', 'A'): 0,
    ('s', 'C'): 1,
    ('A', 'D'): 0,
    ('A', 'B'): 1,
    ('B', 'E'): 0,
    ('B', 'F'): 1,
    ('B', 'C'): 9,   
    ('C', 'F'): 0,
    ('D', 'T'): 0,
    ('E', 'T'): 0,
    ('F', 'E'): 0,    
    ('F', 'T'): 1
}

# DFS com controle de ordem
def dfs(G, u, t, visited, path):
    if u == t:
        return path
    visited.add(u)
    for v in sorted(G[u], key=lambda x: dfs_order.get((u, x), float('inf'))):
        residual = G[u][v]['capacity'] - G[u][v]['flow']
        if residual > 0 and v not in visited:
            result = dfs(G, v, t, visited, path + [(u, v)])
            if result is not None:
                return result
    return None

# Algoritmo de Ford-Fulkerson
def ford_fulkerson(G, source, sink):
    max_flow = 0
    while True:
        visited = set()
        path = dfs(G, source, sink, visited, [])
        if not path:
            break
        flow = min(G[u][v]['capacity'] - G[u][v]['flow'] for u, v in path)
        for u, v in path:
            G[u][v]['flow'] += flow
            if G.has_edge(v, u):
                G[v][u]['flow'] -= flow
            else:
                G.add_edge(v, u, capacity=0, flow=-flow)
        max_flow += flow
    return max_flow

# Executa o algoritmo
max_flow = ford_fulkerson(G, 's', 'T')

# Layout dos nós
pos = {
    's': (0, 1), 'A': (1, 2), 'B': (1, 1), 'C': (1, 0),
    'D': (2, 2), 'E': (2, 1), 'F': (2, 0), 'T': (3, 1)
}

# Apenas arestas com fluxo > 0
used_edges = [(u, v) for (u, v) in original_edges if G[u][v]['flow'] > 0]

# Subgrafo visual final
H = nx.DiGraph()
H.add_nodes_from(G.nodes())
for u, v in used_edges:
    cap = original_edges[(u, v)]
    flow = G[u][v]['flow']
    H.add_edge(u, v, capacity=cap, flow=flow)

# Rótulos de fluxo/capacidade
edge_labels = {
    (u, v): f"{H[u][v]['flow']}/{H[u][v]['capacity']}" for (u, v) in H.edges
}

# Desenha
plt.figure(figsize=(12, 6))
nx.draw(H, pos, with_labels=True, node_size=2500, node_color="lightblue", arrows=True)
nx.draw_networkx_edge_labels(H, pos, edge_labels=edge_labels, font_color='red')

plt.title(f"Fluxo Máximo: {max_flow}")
plt.tight_layout()
plt.show()
