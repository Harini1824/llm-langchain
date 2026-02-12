from dotenv import load_dotenv
load_dotenv()
from pydantic import BaseModel
from langchain_groq import ChatGroq
llm=ChatGroq(model="llama-3.1-8b-instant",temperature=1)
class llm_schema(BaseModel):
    setup:str
    punchline:str

obj=llm_schema(hello="some-setup",punchline="some-punchline")
print(obj)
