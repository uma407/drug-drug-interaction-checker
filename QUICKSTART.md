# Quick Start Guide

## Step 1: Install Dependencies

### Windows:
```bash
install.bat
```

### Or manually:
```bash
pip install -r requirements.txt
```

## Step 2: Test the System

```bash
python test_interactions.py
```

Or on Windows:
```bash
run_test.bat
```

## Step 3: Use the CLI

### Check interactions:
```bash
python cli.py --meds "Aspirin,Warfarin,Ibuprofen"
```

Or on Windows:
```bash
run_cli.bat "Aspirin,Warfarin,Ibuprofen"
```

### Get drug information:
```bash
python cli.py --drug-info "Warfarin"
```

## Step 4: Start the API Server

```bash
python app.py
```

Or on Windows:
```bash
run_api.bat
```

Then visit:
- API: http://localhost:8000
- Documentation: http://localhost:8000/docs

## Example API Request

```bash
curl -X POST "http://localhost:8000/check-interactions" ^
  -H "Content-Type: application/json" ^
  -d "{\"medications\": [\"Aspirin\", \"Warfarin\", \"Ibuprofen\"]}"
```

## Optional: Add OpenAI API Key

For enhanced explanations, create a `.env` file:
```
OPENAI_API_KEY=your_key_here
```

The system works without it using fallback explanations!
