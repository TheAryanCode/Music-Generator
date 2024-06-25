import networkx as nx
import matplotlib.pyplot as plt
import numpy as np

# Create a directed graph
G = nx.DiGraph()

# Define nodes and their transitions
nodes = ['n1', 'n2', 'n3', 'n4', 'n5', 'n6', 'n7']
transitions = {
    'n1': {'n2': 0.6, 'n3': 0.4},
    'n2': {'n3': 0.7, 'n5': 0.3},
    'n3': {'n4': 1.0},
    'n4': {'n1': 0.5, 'n5': 0.5},
    'n5': {'n6': 0.8, 'n7': 0.2},
    'n6': {'n1': 1.0},
    'n7': {'n1': 1.0}
}

# Adding nodes and edges to the graph
for node in nodes:
    G.add_node(node)
for source, targets in transitions.items():
    for target, weight in targets.items():
        G.add_edge(source, target, weight=weight)

# Circular layout
pos = nx.circular_layout(G)

# Draw nodes
nx.draw_networkx_nodes(G, pos, node_size=700, node_color='skyblue', alpha=0.6)

# Draw edges with edge labels showing weights
edge_labels = dict([((u, v,), f'{d["weight"]:.2f}')
                    for u, v, d in G.edges(data=True)])
nx.draw_networkx_edges(G, pos, edge_color='gray', connectionstyle='arc3,rad=0.1', width=2)
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, label_pos=0.3)

# Draw node labels
nx.draw_networkx_labels(G, pos, font_size=10, font_family="sans-serif")

# Set plot details
plt.title('Markov Chain Transition Probabilities')
plt.axis('off')  # Turn off the axis
plt.show()
