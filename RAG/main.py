import warnings
from langchain_mistralai import ChatMistralAI
from langchain_community.document_loaders import TextLoader, PyPDFLoader
from langchain_core.prompts import ChatPromptTemplate
from langchain_text_splitters import RecursiveCharacterTextSplitter
from dotenv import load_dotenv


warnings.filterwarnings('ignore')

load_dotenv()

# data=TextLoader("document loader/logistic_regression.txt")
data=PyPDFLoader("document loader/linear regression.pdf")
docs=data.load()

splitter=RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

chunks=splitter.split_documents(docs)
template=ChatPromptTemplate.from_messages(
    [("system","you are a AI that summarize the text"),
     ("human","{data}")]
)
model=ChatMistralAI(model="mistral-small-2506")

prompt=template.format_messages(data=docs[0].page_content)
result=model.invoke(prompt)
print(result.content)