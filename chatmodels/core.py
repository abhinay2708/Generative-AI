from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

model=ChatMistralAI(model='mistral-small-2506')
response=model.invoke()
print(response.content)