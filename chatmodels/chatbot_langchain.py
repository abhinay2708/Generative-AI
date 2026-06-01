from langchain_mistralai import ChatMistralAI
from langchain.messages import AIMessage, SystemMessage, HumanMessage
from dotenv import load_dotenv

load_dotenv()

model=ChatMistralAI(
    model="mistral-small-2506"
)

messages=[
    SystemMessage(content="You area a funny AI Agent")
]

print('''
      Welcome to Mistral AI
      To exit type exit
      ''')

while True:
    prompt=input("You :")
    messages.append(HumanMessage(content=prompt))
    if prompt=='exit':
        break
    response=model.invoke(messages)
    messages.append(AIMessage(content=response.content))
    print("Bot :",response.content)
    
    