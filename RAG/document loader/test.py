from langchain_community.document_loaders import TextLoader

data=TextLoader("logistic_regression.txt")

docs=data.load()
print(len(docs))