import networkx as nx
import matplotlib.pyplot as plt

# Step 1: Create a graph
G = nx.Graph()

# Step 2: Add nodes (entities)
G.add_node("Shakespeare", type="Author")
G.add_node("Hamlet", type="Play")

# Step 3: Add edges (relationships)
G.add_edge("Shakespeare", "Hamlet", relation="wrote")

# Step 4: Visualize
pos = nx.spring_layout(G)
labels = nx.get_edge_attributes(G, 'relation')

nx.draw(G, pos, with_labels=True, node_color="lightblue", node_size=2000, font_size=12)
nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)

plt.show()
