from langchain_community.document_loaders import PyPDFLoader

data=PyPDFLoader("linear regression.pdf")

docs=data.load()
print(len(docs))