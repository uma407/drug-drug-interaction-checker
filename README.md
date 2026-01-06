# Drug-Drug Interaction Checker (Graph + RAG)

A comprehensive system to detect and explain drug-drug interactions using graph-based analysis and Retrieval-Augmented Generation (RAG).

## Features

- **Graph-based Interaction Detection**: Uses NetworkX to build a drug interaction graph
- **RAG-powered Explanations**: Leverages LangChain to provide detailed explanations of interaction mechanisms
- **Risk Flagging**: Automatically flags risky interaction pairs from medication lists
- **Multiple Interfaces**: Supports both CLI and API endpoints
- **Sample Data Included**: Works out-of-the-box with built-in sample interaction data
- **Comprehensive Disclaimers**: Includes medical disclaimers and system limitations in all outputs

## Project Structure

```
.
├── src/
│   ├── __init__.py
│   ├── data_loader.py          # Data loading and preprocessing
│   ├── graph_builder.py        # NetworkX graph construction
│   ├── rag_system.py           # LangChain RAG for explanations
│   └── interaction_checker.py  # Main interaction checking logic
├── app.py                      # FastAPI application
├── cli.py                      # Command-line interface
├── test_interactions.py        # Test script
├── requirements.txt
└── README.md
```

## Installation

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

**Note**: If you encounter issues, you can install packages individually:
```bash
pip install networkx langchain langchain-openai langchain-community pandas numpy python-dotenv fastapi uvicorn pydantic sentence-transformers faiss-cpu streamlit
```

### Step 2: Set up Environment Variables (OPTIONAL - NOT REQUIRED!)

**IMPORTANT: API Key is OPTIONAL!** The system works perfectly without it.

**Without API Key:**
- ✅ All features work
- ✅ Graph-based detection works
- ✅ Detailed explanations provided
- ✅ No setup needed - just run it!

**With API Key (for enhanced explanations):**
1. Create a `.env` file in the project root
2. Add your OpenAI API key:
```
OPENAI_API_KEY=your_openai_api_key_here
```

The system automatically detects if an API key is present and uses it if available.

## Usage

### Quick Start - Test the System

```bash
python test_interactions.py
```

### Streamlit Web Interface (Recommended)

The easiest way to use the system is through the web interface:

```bash
streamlit run streamlit_app.py
```

Or on Windows:
```bash
run_streamlit.bat
```

Then open your browser to: `http://localhost:8501`

**Features:**
- 🖥️ User-friendly web interface
- 📊 Visual results display
- 🔍 Drug information lookup
- 📥 Download results as JSON
- ⚙️ Settings and statistics

### CLI Usage

Basic usage:
```bash
python cli.py --meds "Aspirin,Warfarin,Ibuprofen"
```

With indirect interactions:
```bash
python cli.py --meds "Aspirin" "Warfarin" "Ibuprofen" --indirect
```

Get information about a specific drug:
```bash
python cli.py --drug-info "Warfarin"
```

Save results to JSON:
```bash
python cli.py --meds "Aspirin,Warfarin" --output results.json
```

View graph statistics:
```bash
python cli.py --stats
```

### API Usage

Start the server:
```bash
python app.py
```

The API will be available at `http://localhost:8000`

#### API Endpoints

**Check Interactions:**
```bash
curl -X POST "http://localhost:8000/check-interactions" \
  -H "Content-Type: application/json" \
  -d '{"medications": ["Aspirin", "Warfarin", "Ibuprofen"], "include_indirect": false}'
```

**Get Drug Info:**
```bash
curl -X POST "http://localhost:8000/drug-info" \
  -H "Content-Type: application/json" \
  -d '{"drug_name": "Warfarin"}'
```

**Get Statistics:**
```bash
curl http://localhost:8000/stats
```

**Health Check:**
```bash
curl http://localhost:8000/health
```

**API Documentation:**
Visit `http://localhost:8000/docs` for interactive API documentation.

## Data Format

The system includes sample interaction data and works out-of-the-box. To use your own DDInter dataset:

1. Place your CSV or JSON file in the project directory
2. Use the `--data-file` option:
```bash
python cli.py --meds "Drug1,Drug2" --data-file your_data.csv
```

Expected CSV format:
- Columns: Drug1, Drug2, Interaction, Severity, Mechanism
- Or any format with drug pairs and interaction information

## Example Output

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
    
    **Clinical Recommendation**: Please consult with a healthcare provider...
```

## Technical Details

- **Graph Library**: NetworkX for building and analyzing drug interaction networks
- **RAG System**: LangChain with FAISS vector store and HuggingFace embeddings
- **LLM**: Optional OpenAI integration for enhanced explanations
- **API Framework**: FastAPI with automatic OpenAPI documentation

## Troubleshooting

1. **Import Errors**: Make sure all dependencies are installed: `pip install -r requirements.txt`
2. **OpenAI Errors**: The system works without OpenAI. Remove or comment out OPENAI_API_KEY if you don't have one.
3. **FAISS Installation**: On some systems, you may need: `pip install faiss-cpu` (or `faiss-gpu` for GPU support)

## License

MIT
