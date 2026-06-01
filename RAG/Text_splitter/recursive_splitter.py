from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

data=TextLoader("notes.txt")
docs=data.load()

splitter=RecursiveCharacterTextSplitter(
    chunk_size=10,
    chunk_overlap=1
)

chunks=splitter.split_documnets(docs)

print(len(chunks))