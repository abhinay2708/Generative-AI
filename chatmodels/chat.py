from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

model=init_chat_model('mistral-small-2506',)

response=model.invoke("What is Data")

print(response.content)