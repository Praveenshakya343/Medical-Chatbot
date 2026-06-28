from helper import load_retriever
from llm import llm
from prompt import prompt

from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda
from langchain_core.runnables import RunnablePassthrough


retriever = load_retriever()


def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)


def build_prompt(inputs):
    return {
        "context": format_docs(inputs["context"]),
        "question": inputs["question"],
    }


answer_chain = (
    RunnableLambda(build_prompt)
    | prompt
    | llm
    | StrOutputParser()
)


rag_chain = (
    {
        "context": retriever,
        "question": RunnablePassthrough(),
    }
    | RunnablePassthrough.assign(
        answer=answer_chain
    )
)