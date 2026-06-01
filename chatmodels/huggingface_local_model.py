from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline

llm=HuggingFacePipeline.from_model_id(
    model_id="TheBloke/TinyLlama-1.1B-Chat-v0.3-AWQ",
    task="text-generation"
)

chat_model=ChatHuggingFace(llm=llm)

response=chat_model.invoke("What is data science")

print(response.content)