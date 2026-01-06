"""
Data loader for DDInter dataset
Handles loading and preprocessing drug interaction data
"""

import pandas as pd
import os
from typing import List, Dict, Tuple, Optional
import json


class DDInterDataLoader:
    """Loads and processes DDInter drug interaction data"""
    
    def __init__(self, data_dir: str = "data/raw"):
        self.data_dir = data_dir
        self.interactions = []
        self.drug_info = {}
        
    def load_from_csv(self, filepath: str) -> pd.DataFrame:
        """Load interaction data from CSV file"""
        try:
            df = pd.read_csv(filepath)
            return df
        except FileNotFoundError:
            print(f"File not found: {filepath}")
            return pd.DataFrame()
    
    def load_from_json(self, filepath: str) -> List[Dict]:
        """Load interaction data from JSON file"""
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
            return data
        except FileNotFoundError:
            print(f"File not found: {filepath}")
            return []
    
    def process_interactions(self, df: pd.DataFrame) -> List[Dict]:
        """
        Process DataFrame into interaction format
        Expected columns: Drug1, Drug2, Interaction, Severity, Mechanism
        """
        interactions = []
        
        # Handle different possible column names
        drug1_col = None
        drug2_col = None
        interaction_col = None
        severity_col = None
        mechanism_col = None
        
        for col in df.columns:
            col_lower = col.lower()
            if 'drug1' in col_lower or 'drug_a' in col_lower or 'drug' in col_lower and '1' in col_lower:
                drug1_col = col
            elif 'drug2' in col_lower or 'drug_b' in col_lower or 'drug' in col_lower and '2' in col_lower:
                drug2_col = col
            elif 'interaction' in col_lower or 'type' in col_lower:
                interaction_col = col
            elif 'severity' in col_lower or 'risk' in col_lower:
                severity_col = col
            elif 'mechanism' in col_lower or 'description' in col_lower:
                mechanism_col = col
        
        # If standard columns not found, use first two columns as drugs
        if not drug1_col:
            drug1_col = df.columns[0] if len(df.columns) > 0 else None
        if not drug2_col:
            drug2_col = df.columns[1] if len(df.columns) > 1 else None
        
        for _, row in df.iterrows():
            if drug1_col and drug2_col:
                drug1 = str(row[drug1_col]).strip()
                drug2 = str(row[drug2_col]).strip()
                
                if drug1 and drug2 and drug1.lower() != 'nan' and drug2.lower() != 'nan':
                    interaction = {
                        'drug1': drug1,
                        'drug2': drug2,
                        'interaction_type': str(row[interaction_col]) if interaction_col else 'Unknown',
                        'severity': str(row[severity_col]) if severity_col else 'Moderate',
                        'mechanism': str(row[mechanism_col]) if mechanism_col else 'Mechanism not specified'
                    }
                    interactions.append(interaction)
        
        return interactions
    
    def create_sample_data(self) -> List[Dict]:
        """Create sample interaction data for testing"""
        sample_interactions = [
            {
                'drug1': 'Aspirin',
                'drug2': 'Warfarin',
                'interaction_type': 'Increased bleeding risk',
                'severity': 'Major',
                'mechanism': 'Both drugs affect platelet function and coagulation. Aspirin inhibits platelet aggregation, while warfarin inhibits vitamin K-dependent clotting factors. Concurrent use significantly increases bleeding risk.'
            },
            {
                'drug1': 'Warfarin',
                'drug2': 'Ibuprofen',
                'interaction_type': 'Increased bleeding risk',
                'severity': 'Major',
                'mechanism': 'Ibuprofen can increase the anticoagulant effect of warfarin by inhibiting platelet function and potentially displacing warfarin from protein binding sites, leading to increased bleeding risk.'
            },
            {
                'drug1': 'Aspirin',
                'drug2': 'Ibuprofen',
                'interaction_type': 'Reduced efficacy',
                'severity': 'Moderate',
                'mechanism': 'Ibuprofen may interfere with the cardioprotective effects of aspirin by competing for the same binding site on cyclooxygenase-1 (COX-1).'
            },
            {
                'drug1': 'Metformin',
                'drug2': 'Alcohol',
                'interaction_type': 'Increased risk of lactic acidosis',
                'severity': 'Moderate',
                'mechanism': 'Alcohol consumption can increase the risk of lactic acidosis when combined with metformin, especially in patients with renal impairment.'
            },
            {
                'drug1': 'Digoxin',
                'drug2': 'Furosemide',
                'interaction_type': 'Increased digoxin toxicity',
                'severity': 'Moderate',
                'mechanism': 'Furosemide can cause hypokalemia, which increases the risk of digoxin toxicity. Diuretic-induced volume depletion may also affect digoxin clearance.'
            },
            {
                'drug1': 'ACE Inhibitor',
                'drug2': 'Potassium supplements',
                'interaction_type': 'Hyperkalemia risk',
                'severity': 'Moderate',
                'mechanism': 'ACE inhibitors reduce potassium excretion, and when combined with potassium supplements, can lead to dangerous hyperkalemia.'
            }
        ]
        return sample_interactions
    
    def load_interactions(self, filepath: Optional[str] = None) -> List[Dict]:
        """Load interactions from file or use sample data"""
        if filepath:
            if filepath.endswith('.csv'):
                df = self.load_from_csv(filepath)
                return self.process_interactions(df)
            elif filepath.endswith('.json'):
                return self.load_from_json(filepath)
        
        # Return sample data if no file provided
        return self.create_sample_data()
    
    def get_drug_list(self) -> List[str]:
        """Get unique list of all drugs in the dataset"""
        drugs = set()
        for interaction in self.interactions:
            drugs.add(interaction['drug1'])
            drugs.add(interaction['drug2'])
        return sorted(list(drugs))
