"""
Test script for Drug-Drug Interaction Checker
"""

from src.interaction_checker import DrugInteractionChecker
import json

def test_basic_functionality():
    """Test basic interaction checking"""
    print("Testing Drug-Drug Interaction Checker...")
    print("="*80)
    
    # Initialize checker (without OpenAI for testing)
    checker = DrugInteractionChecker(use_openai=False)
    
    # Test 1: Check known interactions
    print("\nTest 1: Checking Aspirin + Warfarin + Ibuprofen")
    print("-"*80)
    result = checker.check_medications(["Aspirin", "Warfarin", "Ibuprofen"])
    
    print(f"Found {result['total_interactions_found']} interactions")
    for interaction in result['direct_interactions']:
        print(f"\n  {interaction['drug1']} + {interaction['drug2']}")
        print(f"  Severity: {interaction['severity']}")
        print(f"  Type: {interaction['interaction_type']}")
    
    # Test 2: Check single drug info
    print("\n\nTest 2: Getting info for Warfarin")
    print("-"*80)
    drug_info = checker.get_drug_info("Warfarin")
    print(f"Drug: {drug_info['drug']}")
    print(f"Number of interactions: {drug_info['num_interactions']}")
    for interaction in drug_info['interactions']:
        print(f"  - {interaction['with_drug']}: {interaction['severity']}")
    
    # Test 3: Graph statistics
    print("\n\nTest 3: Graph Statistics")
    print("-"*80)
    stats = checker.get_graph_statistics()
    print(json.dumps(stats, indent=2))
    
    # Test 4: No interactions
    print("\n\nTest 4: Checking medications with no known interactions")
    print("-"*80)
    result = checker.check_medications(["Metformin", "Digoxin"])
    print(f"Found {result['total_interactions_found']} interactions")
    
    print("\n" + "="*80)
    print("All tests completed!")

if __name__ == "__main__":
    test_basic_functionality()
