import os
import sys
from dataclasses import dataclass

import graphviz
import networkx as nx
import matplotlib.pyplot as plt

from gallup import gallup
from gallup.strength_file import get_strengths_from_file, get_people_name_from_path


@dataclass
class PeopleStrengthComparison:
    person1: str
    person2: str
    distance: int


if __name__ == '__main__':
    folder = sys.argv[1]

    people_strength_comparisons = []
    people_paths = [f"{folder}/{filename}" for filename in os.listdir(folder)]
    for i, people_path in enumerate(people_paths):
        strengths1 = get_strengths_from_file(people_path)
        for next_people_path in people_paths[i+1:]:
            strengths2 = get_strengths_from_file(next_people_path)
            distance = gallup.get_distance(strengths1, strengths2)
            people_strength_comparison = PeopleStrengthComparison(
                person1=get_people_name_from_path(people_path),
                person2=get_people_name_from_path(next_people_path),
                distance=distance,
            )
            people_strength_comparisons.append(people_strength_comparison)

    for comparison in sorted(people_strength_comparisons, key=lambda comp: comp.distance):
        print(f"The distance between {comparison.person1} and {comparison.person2} is {comparison.distance}")

    # vizstuff
    # dot = graphviz.Digraph()
    # people = set()
    # for comparison in people_strength_comparisons:
    #     people.add(comparison.person1)
    #     people.add(comparison.person2)
    #
    # for peep in people:
    #     dot.node(peep)
    #
    # for comparison in people_strength_comparisons:
    #     distance = str(comparison.distance)
    #     dot.edge(comparison.person1, comparison.person2, label=distance, minlen=distance)
    # dot.render("people_plot.gv")

    # plot stuff
    # G = nx.Graph()
    # for comp in people_strength_comparisons:
    #     G.add_edge(comp.person1, comp.person2, weight=comp.distance)
    # # pos = nx.spring_layout(G)  # positions for all nodes
    # # nx.draw(G, pos, with_labels=True, node_color='skyblue', node_size=1500, edge_color='k', linewidths=1, font_size=10)
    # # labels = nx.get_edge_attributes(G, 'weight')
    # # nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)
    # # plt.show()
    #
    # # pos = nx.spring_layout(G, seed=42, k=1.5, iterations=100)  # Customize the layout algorithm and spacing
    # # nx.draw(G, pos, with_labels=True, node_color='skyblue', node_size=1500, edge_color='k', linewidths=1, font_size=10)
    # # labels = nx.get_edge_attributes(G, 'weight')
    # # nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)
    # # plt.show()
    #
    # # Compute layout using distances as weights
    # pos = nx.spring_layout(G, weight='weight', seed=42)
    #
    # # Plot the graph with accurate distances
    # nx.draw(G, pos, with_labels=True, node_color='skyblue', node_size=1500, edge_color='k', linewidths=1, font_size=10)
    #
    # # Manually position edge labels to avoid overlap
    # for (u, v, d) in G.edges(data=True):
    #     x = (pos[u][0] + pos[v][0]) / 2
    #     y = (pos[u][1] + pos[v][1]) / 2
    #     plt.text(x, y, d['weight'], fontsize=8,
    #              bbox=dict(facecolor='white', edgecolor='none', boxstyle='round,pad=0.3'))
    #
    # plt.show()
