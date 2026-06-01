from langchain_mistralai import ChatMistralAI
from dotenv import load_dotenv

load_dotenv()

model=ChatMistralAI(model='mistral-small-2506')

messages=[]

print('''
          Welcome to MistralAI
          Ask any question i will try to give you the answers.
          To exit type exit
          ''')

while True:
    prompt=input("You : ")
    messages.append(prompt)
    if prompt=='exit':
        break
    
    response=model.invoke(messages)
    messages.append(response.content)
    print("Bot",response.content)
