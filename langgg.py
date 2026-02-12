from dotenv import load_dotenv
load_dotenv()
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage , SystemMessage, AIMessage
llm=ChatGroq(model="llama-3.1-8b-instant",temperature=1)
message=[
    SystemMessage(content="You are a sweet person"),
    HumanMessage(content="How are you?"),
    AIMessage(content="I am not fine")
]
response = llm.invoke(message)
print(response.content)
        