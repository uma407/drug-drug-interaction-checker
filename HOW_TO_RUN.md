# How to Run - Complete Guide

## ✅ API Key is OPTIONAL - System Works Without It!

### Quick Answer:
- **NO API KEY NEEDED** - Just install dependencies and run!
- API key only provides **enhanced** explanations (optional)
- System works perfectly with fallback explanations

## Step-by-Step Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

**Or install individually:**
```bash
pip install networkx langchain langchain-community pandas numpy python-dotenv fastapi uvicorn pydantic sentence-transformers faiss-cpu
```

### 2. Test the System (No API Key Needed)

```bash
python test_simple.py
```

This will verify everything works without an API key.

### 3. Run CLI

```bash
python cli.py --meds "Aspirin,Warfarin,Ibuprofen"
```

### 4. Run API Server

```bash
python app.py
```

Then visit: http://localhost:8000/docs

## What Works Without API Key

✅ **Graph-based interaction detection** - Full NetworkX graph analysis
✅ **Drug interaction flagging** - Detects all risky pairs
✅ **Detailed explanations** - Uses fallback system with mechanism descriptions
✅ **RAG system** - Uses local embeddings (HuggingFace)
✅ **All features** - Everything works!

## What's Enhanced With API Key

If you add an API key (optional):
- More detailed explanations
- Better context understanding
- Enhanced RAG responses

**But you don't need it!**

## Troubleshooting

### "Module not found" errors
→ Install dependencies: `pip install -r requirements.txt`

### "Could not initialize embeddings"
→ Install: `pip install sentence-transformers torch`

### "FAISS not found"
→ Install: `pip install faiss-cpu`

### System not running?
→ Run `python test_simple.py` to diagnose issues

## Example Output (Without API Key)

```
================================================================================
DRUG INTERACTION CHECK RESULTS
================================================================================

Medications Checked: Aspirin, Warfarin, Ibuprofen
Total Interactions Found: 3

--------------------------------------------------------------------------------
DIRECT INTERACTIONS:
--------------------------------------------------------------------------------

[1] Aspirin + Warfarin
    Severity: Major
    Type: Increased bleeding risk
    Explanation:
    **Interaction between Aspirin and Warfarin**
    
    **Severity**: Major
    **Type**: Increased bleeding risk
    
    **Mechanism**: Both drugs affect platelet function and coagulation...
```

**This works perfectly without any API key!**
