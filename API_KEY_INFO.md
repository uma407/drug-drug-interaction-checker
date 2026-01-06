# API Key Information

## ✅ API Key is OPTIONAL - NOT REQUIRED!

The system works **perfectly without an OpenAI API key**. Here's how:

### Without API Key (Default Mode):
- ✅ Graph-based interaction detection works
- ✅ Drug interaction flagging works
- ✅ Detailed explanations using fallback system
- ✅ All features functional

### With API Key (Enhanced Mode):
- ✅ Everything above PLUS
- ✅ Enhanced RAG explanations using OpenAI GPT
- ✅ More detailed and contextual explanations

## How to Use Without API Key

**Just run the system - it works automatically!**

```bash
# CLI - works without API key
python cli.py --meds "Aspirin,Warfarin,Ibuprofen"

# API - works without API key
python app.py
```

## How to Add API Key (Optional)

If you want enhanced explanations, create a `.env` file:

```
OPENAI_API_KEY=your_key_here
```

**That's it!** The system will automatically detect and use it.

## Current Status

The system checks for API key automatically:
- If found → Uses enhanced RAG with OpenAI
- If not found → Uses fallback explanations (still works great!)

**You don't need to do anything special - just run it!**
