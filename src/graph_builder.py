"""
Graph builder for drug interaction network
Uses NetworkX to construct and analyze interaction graphs
"""

import networkx as nx
from typing import List, Dict, Set, Tuple, Optional
from collections import defaultdict


class DrugInteractionGraph:
    """Builds and manages drug interaction graph using NetworkX"""
    
    def __init__(self):
        self.graph = nx.Graph()
        self.interaction_data = {}  # Store full interaction details
        
    def add_interaction(self, drug1: str, drug2: str, interaction_info: Dict):
        """Add an interaction edge to the graph with metadata"""
        # Normalize drug names
        drug1_norm = drug1.strip().title()
        drug2_norm = drug2.strip().title()
        
        # Add nodes
        self.graph.add_node(drug1_norm)
        self.graph.add_node(drug2_norm)
        
        # Add edge with interaction data
        edge_key = tuple(sorted([drug1_norm, drug2_norm]))
        self.graph.add_edge(drug1_norm, drug2_norm)
        
        # Store interaction details
        if edge_key not in self.interaction_data:
            self.interaction_data[edge_key] = []
        self.interaction_data[edge_key].append(interaction_info)
    
    def build_from_interactions(self, interactions: List[Dict]):
        """Build graph from list of interaction dictionaries"""
        for interaction in interactions:
            self.add_interaction(
                interaction['drug1'],
                interaction['drug2'],
                {
                    'type': interaction.get('interaction_type', 'Unknown'),
                    'severity': interaction.get('severity', 'Moderate'),
                    'mechanism': interaction.get('mechanism', 'Not specified')
                }
            )
    
    def check_interactions(self, medications: List[str]) -> List[Dict]:
        """
        Check for interactions among given medications
        Returns list of flagged interaction pairs
        """
        flagged_pairs = []
        medications_normalized = [med.strip().title() for med in medications]
        
        # Check all pairs
        for i, drug1 in enumerate(medications_normalized):
            for drug2 in medications_normalized[i+1:]:
                if self.graph.has_edge(drug1, drug2):
                    edge_key = tuple(sorted([drug1, drug2]))
                    if edge_key in self.interaction_data:
                        for interaction in self.interaction_data[edge_key]:
                            flagged_pairs.append({
                                'drug1': drug1,
                                'drug2': drug2,
                                'interaction_type': interaction['type'],
                                'severity': interaction['severity'],
                                'mechanism': interaction['mechanism']
                            })
        
        return flagged_pairs
    
    def find_path_interactions(self, medications: List[str], max_path_length: int = 3) -> List[Dict]:
        """
        Find indirect interactions through intermediate drugs
        Useful for finding potential interactions not directly in the database
        """
        indirect_interactions = []
        medications_normalized = [med.strip().title() for med in medications]
        
        for i, drug1 in enumerate(medications_normalized):
            for drug2 in medications_normalized[i+1:]:
                if not self.graph.has_edge(drug1, drug2):
                    # Try to find path
                    try:
                        if nx.has_path(self.graph, drug1, drug2):
                            path = nx.shortest_path(self.graph, drug1, drug2)
                            if len(path) <= max_path_length + 1:
                                indirect_interactions.append({
                                    'drug1': drug1,
                                    'drug2': drug2,
                                    'path': path,
                                    'type': 'Indirect interaction',
                                    'severity': 'Low',
                                    'mechanism': f'Potential indirect interaction through: {" -> ".join(path[1:-1])}'
                                })
                    except (nx.NetworkXNoPath, nx.NodeNotFound):
                        pass
        
        return indirect_interactions
    
    def get_statistics(self) -> Dict:
        """Get graph statistics"""
        return {
            'num_drugs': self.graph.number_of_nodes(),
            'num_interactions': self.graph.number_of_edges(),
            'density': nx.density(self.graph),
            'connected_components': nx.number_connected_components(self.graph)
        }
    
    def get_most_connected_drugs(self, top_n: int = 10) -> List[Tuple[str, int]]:
        """Get drugs with most interactions"""
        degrees = dict(self.graph.degree())
        sorted_drugs = sorted(degrees.items(), key=lambda x: x[1], reverse=True)
        return sorted_drugs[:top_n]
    
    def visualize_graph(self, medications: Optional[List[str]] = None):
        """Visualize the graph (requires matplotlib)"""
        try:
            import matplotlib.pyplot as plt
            
            if medications:
                # Create subgraph with medications and neighbors
                nodes_to_include = set()
                medications_normalized = [med.strip().title() for med in medications]
                for med in medications_normalized:
                    if med in self.graph:
                        nodes_to_include.add(med)
                        nodes_to_include.update(self.graph.neighbors(med))
                subgraph = self.graph.subgraph(nodes_to_include)
            else:
                subgraph = self.graph
            
            plt.figure(figsize=(12, 8))
            pos = nx.spring_layout(subgraph, k=1, iterations=50)
            nx.draw(subgraph, pos, with_labels=True, node_color='lightblue',
                   node_size=1000, font_size=8, font_weight='bold', edge_color='gray')
            plt.title("Drug Interaction Graph")
            plt.tight_layout()
            plt.show()
        except ImportError:
            print("Matplotlib not available for visualization")
