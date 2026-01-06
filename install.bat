@echo off
echo Installing Drug-Drug Interaction Checker Dependencies...
echo.

pip install networkx langchain langchain-openai langchain-community pandas numpy python-dotenv fastapi uvicorn pydantic sentence-transformers faiss-cpu

echo.
echo Installation complete!
echo.
echo Note: If you want enhanced RAG explanations, create a .env file and add your OPENAI_API_KEY
echo.

pause
