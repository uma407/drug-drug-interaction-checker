"""
RAG (Retrieval-Augmented Generation) system for drug interaction explanations
Uses LangChain to provide detailed, context-aware explanations
"""

import os
from typing import List, Dict, Optional
try:
    from langchain_community.embeddings import HuggingFaceEmbeddings
    from langchain_community.vectorstores import FAISS
except ImportError:
    from langchain.embeddings import HuggingFaceEmbeddings
    from langchain.vectorstores import FAISS
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.chains import RetrievalQA
from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from langchain.schema import Document
import json


class InteractionRAGSystem:
    """RAG system for generating detailed interaction explanations"""
    
    def __init__(self, openai_api_key: Optional[str] = None, use_openai: bool = True):
        self.use_openai = use_openai
        self.vectorstore = None
        self.qa_chain = None
        self.embeddings = None
        self.llm = None
        
        # Set up OpenAI if available
        if use_openai and openai_api_key and openai_api_key.strip():
            try:
                os.environ['OPENAI_API_KEY'] = openai_api_key
                self.llm = ChatOpenAI(temperature=0, model_name="gpt-3.5-turbo")
                self.use_openai = True
            except Exception as e:
                print(f"Warning: Could not initialize OpenAI. Using fallback mode. Error: {e}")
                self.llm = None
                self.use_openai = False
        else:
            # Fallback to local embeddings only
            self.llm = None
            self.use_openai = False
        
        # Initialize embeddings (works without OpenAI)
        try:
            self.embeddings = HuggingFaceEmbeddings(
                model_name="sentence-transformers/all-MiniLM-L6-v2"
            )
        except Exception as e:
            print(f"Warning: Could not initialize embeddings. Error: {e}")
            self.embeddings = None
    
    def build_knowledge_base(self, interactions: List[Dict]):
        """Build vector store from interaction data"""
        if not interactions:
            print("Warning: No interactions provided to build knowledge base")
            return
        
        documents = []
        
        for interaction in interactions:
            # Create comprehensive document for each interaction
            doc_text = f"""
            Drug Interaction: {interaction['drug1']} and {interaction['drug2']}
            Interaction Type: {interaction.get('interaction_type', 'Unknown')}
            Severity: {interaction.get('severity', 'Moderate')}
            Mechanism: {interaction.get('mechanism', 'Not specified')}
            
            Clinical Significance: This interaction between {interaction['drug1']} and {interaction['drug2']} 
            is classified as {interaction.get('severity', 'Moderate')} severity. 
            {interaction.get('mechanism', 'The mechanism involves pharmacological interactions between these medications.')}
            """
            
            documents.append(Document(
                page_content=doc_text,
                metadata={
                    'drug1': interaction['drug1'],
                    'drug2': interaction['drug2'],
                    'severity': interaction.get('severity', 'Moderate'),
                    'type': interaction.get('interaction_type', 'Unknown')
                }
            ))
        
        # Split documents
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )
        splits = text_splitter.split_documents(documents)
        
        # Create vector store only if embeddings are available
        if self.embeddings:
            try:
                self.vectorstore = FAISS.from_documents(splits, self.embeddings)
            except Exception as e:
                print(f"Warning: Could not create vector store. Using fallback mode. Error: {e}")
                self.vectorstore = None
        else:
            self.vectorstore = None
        
        # Create QA chain if LLM is available
        if self.llm and self.vectorstore:
            try:
                prompt_template = """You are a clinical pharmacist expert in drug-drug interactions. 
                Use the following pieces of context to answer the question about drug interactions.
                Provide detailed, clinically relevant explanations.

                Context: {context}

                Question: {question}

                Answer: Provide a clear, detailed explanation of the drug interaction, including:
                1. The nature of the interaction
                2. The underlying mechanism
                3. Clinical significance and risk level
                4. Recommendations for management

                Answer:"""
                
                PROMPT = PromptTemplate(
                    template=prompt_template,
                    input_variables=["context", "question"]
                )
                
                self.qa_chain = RetrievalQA.from_chain_type(
                    llm=self.llm,
                    chain_type="stuff",
                    retriever=self.vectorstore.as_retriever(search_kwargs={"k": 3}),
                    chain_type_kwargs={"prompt": PROMPT},
                    return_source_documents=True
                )
            except Exception as e:
                print(f"Warning: Could not create QA chain. Using fallback mode. Error: {e}")
                self.qa_chain = None
    
    def get_explanation(self, drug1: str, drug2: str, interaction_info: Dict) -> str:
        """Get detailed explanation for an interaction"""
        
        # If we have LLM, use RAG
        if self.qa_chain:
            question = f"What is the interaction between {drug1} and {drug2}? Explain the mechanism and clinical significance. Include appropriate medical disclaimers."
            try:
                result = self.qa_chain({"query": question})
                explanation = result['result']
                # Append disclaimer to RAG-generated explanations
                disclaimer = self._get_disclaimer()
                return f"{explanation}\n\n{disclaimer}"
            except Exception as e:
                print(f"Error in RAG query: {e}")
                return self._get_fallback_explanation(drug1, drug2, interaction_info)
        
        # Fallback: use retrieval only
        elif self.vectorstore:
            query = f"{drug1} and {drug2} interaction mechanism"
            docs = self.vectorstore.similarity_search(query, k=2)
            if docs:
                explanation = docs[0].page_content
                disclaimer = self._get_disclaimer()
                return f"{explanation}\n\n{disclaimer}"
            else:
                return self._get_fallback_explanation(drug1, drug2, interaction_info)
        
        # Final fallback: use provided mechanism
        else:
            return self._get_fallback_explanation(drug1, drug2, interaction_info)
    
    def _get_fallback_explanation(self, drug1: str, drug2: str, interaction_info: Dict) -> str:
        """Generate fallback explanation from interaction info"""
        mechanism = interaction_info.get('mechanism', 'Mechanism not fully understood.')
        severity = interaction_info.get('severity', 'Moderate')
        interaction_type = interaction_info.get('type', 'Drug interaction')
        
        disclaimer = self._get_disclaimer()
        
        explanation = f"""
        **Interaction between {drug1} and {drug2}**
        
        **Severity**: {severity}
        **Type**: {interaction_type}
        
        **Mechanism**: {mechanism}
        
        **Clinical Recommendation**: Please consult with a healthcare provider before taking these medications together. 
        The {severity.lower()} severity of this interaction requires careful monitoring and potential dose adjustments.
        
        {disclaimer}
        """
        
        return explanation.strip()
    
    def _get_disclaimer(self) -> str:
        """Get disclaimers and limitations for RAG system"""
        return """
        **DISCLAIMERS AND LIMITATIONS:**
        
        **Medical Disclaimer**: This information is for educational purposes only and does not constitute medical advice. 
        Always consult with a qualified healthcare professional before making any changes to your medication regimen.
        
        **System Limitations**:
        - This system may not include all known drug interactions
        - Interaction severity and mechanisms are based on available data and may not reflect individual patient circumstances
        - The database may not be comprehensive or up-to-date
        - Individual patient factors (age, genetics, comorbidities) are not considered
        - This tool should not replace professional medical judgment
        
        **RAG System Limitations**:
        - Explanations are generated from available data and may not cover all clinical scenarios
        - The system uses pattern matching and similarity search, which may not capture all nuances
        - Without OpenAI API key, explanations use fallback mechanisms that may be less detailed
        - Vector similarity search may retrieve related but not identical interactions
        
        **Data Limitations**:
        - Sample data is limited and may not represent all drug interactions
        - Clinical significance may vary based on patient-specific factors
        - Drug interactions can be influenced by dosage, timing, and patient characteristics
        
        **Always verify information with authoritative medical sources and consult healthcare providers.**
        """
    
    def enhance_explanation(self, base_explanation: str, additional_context: Optional[str] = None) -> str:
        """Enhance explanation with additional context using RAG"""
        if self.qa_chain and additional_context:
            question = f"Based on this interaction: {base_explanation}. {additional_context}"
            try:
                result = self.qa_chain({"query": question})
                return result['result']
            except Exception as e:
                print(f"Error enhancing explanation: {e}")
                return base_explanation
        
        return base_explanation
