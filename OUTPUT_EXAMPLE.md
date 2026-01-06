# Output Example - What the System Shows

## CLI Output Example

When you run: `python cli.py --meds "Aspirin,Warfarin,Ibuprofen"`

### Summary Section:
```
Medications Checked: Aspirin, Warfarin, Ibuprofen
Total Interactions Found: 3
```

### Interaction Details:

#### 1. Aspirin + Warfarin (Major Severity)
- **Type**: Increased bleeding risk
- **Mechanism**: Both drugs affect platelet function and coagulation. Aspirin inhibits platelet aggregation, while warfarin inhibits vitamin K-dependent clotting factors. Concurrent use significantly increases bleeding risk.
- **Clinical Recommendation**: Consult healthcare provider, careful monitoring required
- **Full Explanation**: Includes detailed mechanism and disclaimers

#### 2. Warfarin + Ibuprofen (Major Severity)
- **Type**: Increased bleeding risk
- **Mechanism**: Ibuprofen can increase the anticoagulant effect of warfarin by inhibiting platelet function and potentially displacing warfarin from protein binding sites, leading to increased bleeding risk.
- **Clinical Recommendation**: Consult healthcare provider, careful monitoring required

#### 3. Aspirin + Ibuprofen (Moderate Severity)
- **Type**: Reduced efficacy
- **Mechanism**: Ibuprofen may interfere with the cardioprotective effects of aspirin by competing for the same binding site on cyclooxygenase-1 (COX-1).
- **Clinical Recommendation**: Consult healthcare provider, careful monitoring required

### Graph Statistics:
```
num_drugs: 9
num_interactions: 6
density: 0.167
connected_components: 4
```

### Disclaimers:
Every output includes comprehensive disclaimers about:
- Medical disclaimer (educational purposes only)
- System limitations
- RAG system limitations
- Data limitations
- Recommendation to consult healthcare professionals

## Streamlit Web Interface Output

The Streamlit interface provides:

1. **Visual Dashboard**:
   - Metrics showing: Medications Checked, Interactions Found, Drugs in Database
   - Color-coded severity indicators (Major=Red, Moderate=Yellow, Minor=Green)

2. **Expandable Interaction Cards**:
   - Each interaction in an expandable card
   - Shows: Drug pair, Severity, Type, Mechanism, Full explanation
   - Easy to read and navigate

3. **Drug Lookup Feature**:
   - Search for individual drugs
   - Shows all known interactions for that drug
   - Displays interaction details

4. **Settings Sidebar**:
   - API key status indicator
   - Option to include indirect interactions
   - Graph statistics viewer
   - About section

5. **Download Feature**:
   - Download results as JSON file
   - Save for records or further analysis

6. **Visual Enhancements**:
   - Color-coded severity levels
   - Clean, modern interface
   - Responsive design
   - Professional medical appearance

## What Each Output Contains

### For Each Interaction:
1. **Drug Pair**: The two medications that interact
2. **Severity Level**: Major, Moderate, or Minor
3. **Interaction Type**: Category of interaction (e.g., "Increased bleeding risk")
4. **Mechanism**: Detailed explanation of how the drugs interact
5. **Clinical Recommendation**: Guidance on what to do
6. **Full Explanation**: Comprehensive details including disclaimers

### System Information:
- Total medications checked
- Number of interactions found
- Graph statistics
- Database information

### Disclaimers:
- Medical disclaimer
- System limitations
- RAG limitations
- Data limitations
- Professional consultation recommendation

## How to View Output

### Option 1: Streamlit (Recommended - Visual)
```bash
streamlit run streamlit_app.py
```
Then open browser to: http://localhost:8501

### Option 2: CLI (Text-based)
```bash
python cli.py --meds "Aspirin,Warfarin,Ibuprofen"
```

### Option 3: API (JSON)
```bash
python app.py
```
Then use API endpoints to get JSON responses

### Option 4: Test Script
```bash
python test_simple.py
```
Shows basic functionality test
