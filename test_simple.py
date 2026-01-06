"""
Simple test to verify the system works without API key
"""

print("="*80)
print("Testing Drug-Drug Interaction Checker (No API Key Required)")
print("="*80)
print()

try:
    print("Step 1: Importing modules...")
    from src.interaction_checker import DrugInteractionChecker
    print("[OK] Imports successful")
    print()
    
    print("Step 2: Initializing checker (without API key)...")
    checker = DrugInteractionChecker(openai_api_key=None, use_openai=False)
    print("[OK] Checker initialized successfully")
    print()
    
    print("Step 3: Testing interaction check...")
    result = checker.check_medications(["Aspirin", "Warfarin"])
    print(f"[OK] Found {result['total_interactions_found']} interactions")
    print()
    
    print("Step 4: Testing drug info...")
    drug_info = checker.get_drug_info("Warfarin")
    print(f"[OK] Drug info retrieved: {drug_info['num_interactions']} interactions found")
    print()
    
    print("Step 5: Testing graph statistics...")
    stats = checker.get_graph_statistics()
    print(f"[OK] Graph stats: {stats['num_drugs']} drugs, {stats['num_interactions']} interactions")
    print()
    
    print("="*80)
    print("ALL TESTS PASSED - System works without API key!")
    print("="*80)
    print()
    print("Sample interaction result:")
    if result['direct_interactions']:
        interaction = result['direct_interactions'][0]
        print(f"  {interaction['drug1']} + {interaction['drug2']}")
        print(f"  Severity: {interaction['severity']}")
        print(f"  Explanation: {interaction['explanation'][:100]}...")
    
except ImportError as e:
    print(f"ERROR: Import Error: {e}")
    print("Please install dependencies: pip install -r requirements.txt")
except Exception as e:
    print(f"ERROR: {e}")
    import traceback
    traceback.print_exc()
