from dotenv import load_dotenv
load_dotenv()
from langchain_groq import ChatGroq
llm=ChatGroq(model="llama-3.1-8b-instant",temperature=0)
from langchain_community.tools import DuckDuckGoSearchRun
search_tool=DuckDuckGoSearchRun(description="this is tool to search news")
from langchain_community.tools import WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper
wikipedia_tool=WikipediaQueryRun(api_wrapper=WikipediaAPIWrapper(),description="this is tool to search wikipedia")
from langchain.tools import tool 
@tool  
def enterprise_tool(query:str)->str:
  """This tool is to send emails to employees"""
  return "Email send"
Toolkit=[search_tool,wikipedia_tool,enterprise_tool]
from langchain.agents import create_agent
model = ChatGroq(
  model="llama-3.1-8b-instant",
  temperature=0.1,
  max_tokens=1000,
  timeout=30
)

agent = create_agent(
    model,
    tools=Toolkit
)
question="what is current news in america?"
for step in agent.stream(
  {"messages":[{"role":"user","content":question}]},
  stream_mode="values",
):
  step["messages"][-1].pretty_print()
response=llm.invoke("What is the current news in america?")
print(response.content)
llm_binded=llm.bind_tools(Toolkit)
res2=llm_binded.invoke("What is the current news in America?")
print(res2)
