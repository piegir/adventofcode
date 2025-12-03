from data import computer_pairs
import networkx as nx

computer_graph = nx.Graph(computer_pairs)

print(computer_graph)
largest_clique = sorted(list(nx.find_cliques(computer_graph)),
                        key=lambda x: len(x))[-1]
password = ",".join(sorted(largest_clique))
print(password)
