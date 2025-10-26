import networkx as nx
import matplotlib.pyplot as plt

def generate_graph():
    G = nx.Graph()

    vertices = [1,2,3,4,5]
    G.add_nodes_from(vertices)

    edges = [
        (1,2), (1,5), (1,3),
        (2,3), (2,4), (2,5), (5,4), 
        (4,3) 
        ]

    G.add_edges_from(edges)

    return G

G = generate_graph()

nx.draw(G, with_labels=True, node_color='lightblue', edge_color='gray', node_size=800)
plt.title("Sample Graph G(V, E)")
plt.show()