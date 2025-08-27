# LangChainDoc - AI Powered Documentation Helper Bot

LangChainDoc is a **Streamlit-based AI chatbot** that helps users interact with documentation in a conversational way.  
It leverages **LLMs (Large Language Models)** along with **Pinecone (as a vector store)** to store and retrieve embeddings efficiently.  

---

## 🚀 Features
- Simple **Streamlit UI** with a clean input box for prompts.  
- Conversational interface with **chat history preserved** across turns.  
- Scrollable **chat container** for better readability of past conversations.  
- Backend integration with `run_llm` to handle responses from the AI model.  
- **Pinecone vector database** for semantic search and retrieval of relevant context.  
- User and AI messages displayed in a **chat-style layout**.  

---

## 📂 Project Structure

project/
│── main.py              # Streamlit UI code
│── backend/
│   └── core.py          # Contains run_llm() function to call the LLM
│── README.md            # Project documentation

---

## ▶️ Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/git-cicada/langchain-doc-support-app
cd langchaindoc
```

### 2. Install dependencies

Make sure you have Python 3.9+ and pip installed.
```
pip install -r requirements.txt
```

### 3. Set up Pinecone
	•	Create a Pinecone account: https://www.pinecone.io
	•	Get your API key and environment details.
	•	Store them in an .env file like this:

```bash
PINECONE_API_KEY=your_pinecone_api_key
PINECONE_ENVIRONMENT=your_environment
```

### 4. Run Streamlit app
```bash
streamlit run main.py
```
### Sample Output
![alt text](image.png)