"""
Main interaction checker that combines graph analysis and RAG
"""

from typing import List, Dict, Optional
from .data_loader import DDInterDataLoader
from .graph_builder import DrugInteractionGraph
from .rag_system import InteractionRAGSystem


class DrugInteractionChecker:
    """Main class for checking drug interactions"""
    
    def __init__(self, data_file: Optional[str] = None, openai_api_key: Optional[str] = None, use_openai: bool = True):
        # Initialize components
        self.data_loader = DDInterDataLoader()
        self.graph = DrugInteractionGraph()
        self.rag_system = InteractionRAGSystem(openai_api_key=openai_api_key, use_openai=use_openai)
        
        # Load data
        interactions = self.data_loader.load_interactions(data_file)
        self.interactions = interactions
        
        # Build graph
        self.graph.build_from_interactions(interactions)
        
        # Build RAG knowledge base
        self.rag_system.build_knowledge_base(interactions)
    
    def check_medications(self, medications: List[str], include_indirect: bool = False) -> Dict:
        """
        Check a list of medications for interactions
        
        Args:
            medications: List of medication names
            include_indirect: Whether to include indirect interactions
        
        Returns:
            Dictionary with flagged interactions and explanations
        """
        # Normalize medication names
        medications = [med.strip() for med in medications if med.strip()]
        
        # Check direct interactions
        flagged_pairs = self.graph.check_interactions(medications)
        
        # Get explanations for each interaction
        results = []
        for pair in flagged_pairs:
            explanation = self.rag_system.get_explanation(
                pair['drug1'],
                pair['drug2'],
                pair
            )
            
            results.append({
                'drug1': pair['drug1'],
                'drug2': pair['drug2'],
                'severity': pair['severity'],
                'interaction_type': pair['interaction_type'],
                'mechanism': pair['mechanism'],
                'explanation': explanation
            })
        
        # Check indirect interactions if requested
        indirect_results = []
        if include_indirect:
            indirect_pairs = self.graph.find_path_interactions(medications)
            for pair in indirect_pairs:
                indirect_results.append({
                    'drug1': pair['drug1'],
                    'drug2': pair['drug2'],
                    'severity': pair['severity'],
                    'interaction_type': pair['type'],
                    'path': pair['path'],
                    'explanation': pair['mechanism']
                })
        
        # Sort by severity (Major > Moderate > Minor)
        severity_order = {'Major': 3, 'Moderate': 2, 'Minor': 1, 'Low': 0}
        results.sort(key=lambda x: severity_order.get(x['severity'], 0), reverse=True)
        
        return {
            'medications_checked': medications,
            'total_interactions_found': len(results),
            'direct_interactions': results,
            'indirect_interactions': indirect_results if include_indirect else [],
            'graph_stats': self.graph.get_statistics(),
            'disclaimer': 'This information is for educational purposes only. Always consult healthcare professionals for medical advice.'
        }
    
    def get_drug_info(self, drug_name: str) -> Dict:
        """Get information about a specific drug and its interactions"""
        drug_normalized = drug_name.strip().title()
        
        if drug_normalized not in self.graph.graph:
            return {
                'drug': drug_normalized,
                'found': False,
                'message': 'Drug not found in database'
            }
        
        # Get all neighbors (interacting drugs)
        neighbors = list(self.graph.graph.neighbors(drug_normalized))
        
        # Get interaction details
        interactions = []
        for neighbor in neighbors:
            edge_key = tuple(sorted([drug_normalized, neighbor]))
            if edge_key in self.graph.interaction_data:
                for interaction in self.graph.interaction_data[edge_key]:
                    interactions.append({
                        'with_drug': neighbor,
                        'severity': interaction['severity'],
                        'type': interaction['type'],
                        'mechanism': interaction['mechanism']
                    })
        
        return {
            'drug': drug_normalized,
            'found': True,
            'num_interactions': len(neighbors),
            'interactions': interactions
        }
    
    def get_graph_statistics(self) -> Dict:
        """Get statistics about the interaction graph"""
        return self.graph.get_statistics()
