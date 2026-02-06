from langgraph.graph import StateGraph,END,START
from typing import List,TypedDict
from dotenv import load_dotenv
import os
import requests
from files import chunks
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage,HumanMessage
from importlib.metadata import distributions 

load_dotenv()

model=ChatGroq(
    model="llama-3.1-8b-instant",
    api_key=os.getenv("GROQ_API_KEY")
)


class Agent(TypedDict):
    query:str
    depend:list[str]
    system_depend:list[str]
    miss_depend:set

def understanding_code(state:Agent) -> Agent:
    prompt='''hey u are a top class python genius. analyze the code and tell me whats missing pip install,are missing according to the code requirements.!!
    !!!!!always print a list of those imports !!!!
    for example:
    [langchain_groq,requests,os]

    only provide the list of missing imports !!!
    
    '''

    

    messages=[
        SystemMessage(content=prompt),
        HumanMessage(content=f"here are the codes {chunks}")
    ]
    response=model.invoke(messages).content

    state["depend"]=response
    return state


def system_imports(state:Agent) -> Agent:
    installed=set()
    for dis in distributions():
        installed.add(dis.metadata['Name'].lower())
    installed_import_system=list(installed)

    state["system_depend"]=installed_import_system

    return state


def checking_the_missing_imports(state:Agent) -> Agent:
    missing=set(state["system_depend"]) & set(state["depend"])

    state["miss_depend"]=missing
    return state


graph=StateGraph(Agent)
graph.add_node("check",understanding_code)
graph.add_node("system",system_imports)
graph.add_node("missing",checking_the_missing_imports)

graph.add_edge(START,"check")
graph.add_edge("check","system")
graph.add_edge("system","missing")
graph.add_edge("missing",END)

app=graph.compile()
queryy="find the missing imports "

results=app.invoke({"query":queryy})
print(results["system_depend"])
print(results["miss_depend"])

print(results["depend"])





