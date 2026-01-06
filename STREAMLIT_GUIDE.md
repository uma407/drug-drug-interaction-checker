# Streamlit Web Interface Guide

## Quick Start

### 1. Install Streamlit (if not already installed)
```bash
pip install streamlit
```

### 2. Run the Streamlit App
```bash
streamlit run streamlit_app.py
```

Or on Windows:
```bash
run_streamlit.bat
```

### 3. Open Browser
The app will automatically open at: `http://localhost:8501`

If it doesn't open automatically, manually navigate to that URL.

## Features

### Main Interface

1. **Medication Input**
   - Two input methods:
     - Comma-separated: `Aspirin, Warfarin, Ibuprofen`
     - One per line: Enter each drug on a new line
   - Click "Check Interactions" button

2. **Results Display**
   - **Summary Metrics**: Shows counts at the top
   - **Direct Interactions**: Expandable cards for each interaction
   - **Indirect Interactions**: If enabled, shows pathway interactions
   - **Disclaimer**: Always visible at bottom

3. **Drug Lookup**
   - Enter a single drug name
   - Click "Lookup Drug"
   - See all known interactions for that drug

### Sidebar Features

1. **Settings**
   - API Key Status: Shows if OpenAI RAG is enabled
   - Include Indirect Interactions: Checkbox to enable path-based interactions

2. **Statistics**
   - Click "View Graph Statistics" to see database info

3. **About Section**
   - Information about the system

## Using the Interface

### Step 1: Enter Medications
Type your medications in the input field:
- Example: `Aspirin, Warfarin, Ibuprofen`
- Or one per line

### Step 2: Click Check
Click the "🔍 Check Interactions" button

### Step 3: Review Results
- See summary metrics
- Expand each interaction card to see details
- Read mechanisms and recommendations
- Review disclaimers

### Step 4: Download (Optional)
Click "📥 Download Results as JSON" to save results

## Visual Indicators

- **Red (Major)**: High-risk interactions requiring immediate attention
- **Yellow (Moderate)**: Moderate-risk interactions requiring monitoring
- **Green (Minor)**: Low-risk interactions

## Tips

1. **Drug Names**: Use common drug names (e.g., "Aspirin" not "Acetylsalicylic acid")
2. **Multiple Checks**: You can check different combinations without restarting
3. **Lookup Feature**: Use the drug lookup to explore the database
4. **Settings**: Enable indirect interactions to find pathway-based interactions

## Troubleshooting

### App won't start
- Make sure Streamlit is installed: `pip install streamlit`
- Check Python version: `python --version` (should be 3.8+)
- Try: `py -3.12 -m streamlit run streamlit_app.py`

### Port already in use
- Streamlit will try to use port 8501
- If busy, it will try 8502, 8503, etc.
- Or stop other Streamlit apps first

### No results showing
- Make sure you entered valid drug names
- Check that drugs exist in the database
- Try known drugs like "Aspirin", "Warfarin", "Ibuprofen"

### Slow loading
- First run may be slow (loading embeddings)
- Subsequent checks are faster
- Large drug lists may take longer

## Keyboard Shortcuts

- `R`: Rerun the app
- `C`: Clear cache
- `?`: Show keyboard shortcuts

## Browser Compatibility

Works best with:
- Chrome/Edge (recommended)
- Firefox
- Safari

## Mobile View

The interface is responsive and works on mobile devices, though desktop is recommended for best experience.
