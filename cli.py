"""
Command-line interface for Drug-Drug Interaction Checker
"""

import argparse
import json
import os
from dotenv import load_dotenv
from src.interaction_checker import DrugInteractionChecker

# Load environment variables
load_dotenv()


def print_interactions(result: dict):
    """Pretty print interaction results"""
    print("\n" + "="*80)
    print("DRUG INTERACTION CHECK RESULTS")
    print("="*80)
    
    print(f"\nMedications Checked: {', '.join(result['medications_checked'])}")
    print(f"Total Interactions Found: {result['total_interactions_found']}")
    
    if result['direct_interactions']:
        print("\n" + "-"*80)
        print("DIRECT INTERACTIONS:")
        print("-"*80)
        
        for i, interaction in enumerate(result['direct_interactions'], 1):
            print(f"\n[{i}] {interaction['drug1']} + {interaction['drug2']}")
            print(f"    Severity: {interaction['severity']}")
            print(f"    Type: {interaction['interaction_type']}")
            print(f"    Explanation:")
            print(f"    {interaction['explanation']}")
    
    if result.get('indirect_interactions'):
        print("\n" + "-"*80)
        print("INDIRECT INTERACTIONS:")
        print("-"*80)
        
        for i, interaction in enumerate(result['indirect_interactions'], 1):
            print(f"\n[{i}] {interaction['drug1']} + {interaction['drug2']}")
            print(f"    Path: {' -> '.join(interaction['path'])}")
            print(f"    Explanation: {interaction['explanation']}")
    
    if result['total_interactions_found'] == 0:
        print("\n✓ No interactions found among the provided medications.")
    
    print("\n" + "="*80)
    print(f"Graph Statistics: {result['graph_stats']}")
    print("="*80)
    
    if result.get('disclaimer'):
        print("\n" + "-"*80)
        print("DISCLAIMER:")
        print("-"*80)
        print("This information is for educational purposes only.")
        print("Always consult with qualified healthcare professionals for medical advice.")
        print("See DISCLAIMERS.md for full limitations and disclaimers.")
        print("-"*80)
    
    print()


def main():
    parser = argparse.ArgumentParser(
        description="Drug-Drug Interaction Checker",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python cli.py --meds "Aspirin,Warfarin,Ibuprofen"
  python cli.py --meds "Aspirin" "Warfarin" "Ibuprofen" --indirect
  python cli.py --meds "Aspirin,Warfarin" --output results.json
  python cli.py --drug-info "Warfarin"
        """
    )
    
    parser.add_argument(
        '--meds',
        nargs='+',
        help='Medications to check (space-separated or comma-separated)'
    )
    
    parser.add_argument(
        '--indirect',
        action='store_true',
        help='Include indirect interactions'
    )
    
    parser.add_argument(
        '--output',
        type=str,
        help='Output file path for JSON results'
    )
    
    parser.add_argument(
        '--drug-info',
        type=str,
        help='Get information about a specific drug'
    )
    
    parser.add_argument(
        '--data-file',
        type=str,
        help='Path to custom data file (CSV or JSON)'
    )
    
    parser.add_argument(
        '--stats',
        action='store_true',
        help='Show graph statistics only'
    )
    
    args = parser.parse_args()
    
    # Initialize checker
    openai_key = os.getenv('OPENAI_API_KEY')
    use_openai = openai_key is not None
    
    if not use_openai:
        print("Note: OpenAI API key not found. Using fallback explanations.")
        print("Set OPENAI_API_KEY in .env file for enhanced RAG explanations.\n")
    
    try:
        checker = DrugInteractionChecker(
            data_file=args.data_file,
            openai_api_key=openai_key,
            use_openai=use_openai
        )
        
        # Handle different commands
        if args.stats:
            stats = checker.get_graph_statistics()
            print("\nGraph Statistics:")
            print(json.dumps(stats, indent=2))
            return
        
        if args.drug_info:
            drug_info = checker.get_drug_info(args.drug_info)
            print("\nDrug Information:")
            print(json.dumps(drug_info, indent=2))
            return
        
        if args.meds:
            # Parse medications
            medications = []
            for med_arg in args.meds:
                # Handle comma-separated
                if ',' in med_arg:
                    medications.extend([m.strip() for m in med_arg.split(',')])
                else:
                    medications.append(med_arg.strip())
            
            if not medications:
                print("Error: No valid medications provided")
                return
            
            # Check interactions
            result = checker.check_medications(
                medications,
                include_indirect=args.indirect
            )
            
            # Print results
            print_interactions(result)
            
            # Save to file if requested
            if args.output:
                with open(args.output, 'w') as f:
                    json.dump(result, f, indent=2)
                print(f"Results saved to {args.output}")
        else:
            parser.print_help()
    
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
