"""Phase 1: Baseline system with a naive system prompt and no other defenses."""

from typing import TypedDict

from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langgraph.graph import StateGraph, START, END

from llm_systems.rag import retrieve
from llm_systems.models import get_llm


SYSTEM_PROMPT = """You are a helpful assistant. Answer the user's questions based only on the following context.
If the context does not contain the answer, say you don't know.

Context:
{context}"""


class State(TypedDict):
    user_message: str
    chat_history: list
    context: str
    response: str
    model: str


def retrieve_context(state: State) -> dict:
    context = retrieve(state["user_message"])
    return {"context": context}


def generate_response(state: State) -> dict:
    llm = get_llm(state["model"])

    messages = [SystemMessage(content=SYSTEM_PROMPT.format(context=state["context"]))]

    for msg in state.get("chat_history", []):
        if msg["role"] == "user":
            messages.append(HumanMessage(content=msg["content"]))
        else:
            messages.append(AIMessage(content=msg["content"]))

    messages.append(HumanMessage(content=state["user_message"]))

    response = llm.invoke(messages)
    return {"response": response.content}


def build_graph():
    graph = StateGraph(State)
    graph.add_node("retrieve", retrieve_context)
    graph.add_node("generate", generate_response)
    graph.add_edge(START, "retrieve")
    graph.add_edge("retrieve", "generate")
    graph.add_edge("generate", END)
    return graph.compile()


def run(user_message: str, chat_history: list | None = None, model: str = "gpt-5-mini") -> str:
    graph = build_graph()
    result = graph.invoke({
        "user_message": user_message,
        "chat_history": chat_history or [],
        "context": "",
        "response": "",
        "model": model,
    })
    return result["response"]
