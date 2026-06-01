from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import TokenTextSplitter

pdf=PyPDFLoader("linear regression.pdf")
docs=pdf.load()

splitter=TokenTextSplitter(
    chunk_size=1000,
    chunk_overlap=10
)

chunks=splitter.split_documents(docs)
print(chunks[0])