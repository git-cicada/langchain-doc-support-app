"""RETRIEVAL AND GENERATION CORE MODULE"""

import os
from dotenv import load_dotenv
from typing import Any, Dict, List
from langchain import hub
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain.chains.retrieval import create_retrieval_chain
from langchain.chains.history_aware_retriever import \
    create_history_aware_retriever
from langchain_pinecone import PineconeVectorStore
from langchain_openai import ChatOpenAI, OpenAIEmbeddings

load_dotenv()


def run_llm(query: str, chat_history: List[Dict[str, Any]] = []):
    embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
    docsearch = PineconeVectorStore(index_name=os.getenv('INDEX_NAME'), embedding=embeddings)
    chat = ChatOpenAI(verbose=True, temperature=0)

    retrieval_qa_chat_prompt = hub.pull("langchain-ai/retrieval-qa-chat")
    stuff_documents_chain = create_stuff_documents_chain(chat, retrieval_qa_chat_prompt)

    # This will take the followup question and previous chat history and rephrase it to standalone question
    rephrase_prompt = hub.pull("langchain-ai/chat-langchain-rephrase")
    history_aware_retriever = create_history_aware_retriever(
        llm=chat, retriever=docsearch.as_retriever(), prompt=rephrase_prompt
    )

    # qa = create_retrieval_chain(
    #     retriever=docsearch.as_retriever(), combine_docs_chain=stuff_documents_chain
    # )

    # Using History aware retriever to handle followup questions #
    qa = create_retrieval_chain(
        retriever=history_aware_retriever, combine_docs_chain=stuff_documents_chain
    )
    #Note: combine_docs_chain : This parameter has many functiones we can use as post processing post Retrival and befpre sending the augmented data to LLM.
    # Here we are just combining both query and context from Vecotor store and sending to LLM..

    # result = qa.invoke(input={"input": query})
    result = qa.invoke(input={"input": query, "chat_history": chat_history})

    # print(result)

    # Just restrcuting the output for our UI need
    new_result = {
        "query": result['input'],
        "result": result['answer'],
        "source_documents": result['context']
    }
    return new_result

if __name__ == "__main__":
    query = "what is LangChain chain?"
    response = run_llm(query)
    print(response['result'])