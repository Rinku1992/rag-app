from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableParallel, RunnableLambda
from config import DATA_PATH, DB_PATH, OPENAI_EMBEDDING, OPENAI_API_KEY

def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

def load_rag_chain():
    embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
    vectordb = Chroma(persist_directory="./vectorstore", embedding_function=embeddings)
    retriever = vectordb.as_retriever(search_kwargs={"k": 4})

    prompt = ChatPromptTemplate.from_template("""
    Use ONLY the following context to answer the question.
    If the answer is not in the context, reply strictly with "I don’t know."

    Context:
    {context}

    Question: {question}
    Answer:
    """)

    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0,api_key=OPENAI_API_KEY)

    rag_chain = (
        {
            "context": RunnableLambda(lambda x: retriever.invoke(x["question"])) | RunnableLambda(format_docs),
            "question": RunnableLambda(lambda x: x["question"]),
        }
        | prompt
        | llm
    )

    return rag_chain