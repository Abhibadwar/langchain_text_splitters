from langchain.text_splitter import CharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader("RAG\Document Loader\Statistics Notes.pdf")
document = loader.load()


text_splitter = CharacterTextSplitter(
    separator="",
    chunk_size=100,
    chunk_overlap=0

)
result = text_splitter.split_documents(document)

print(result[1].page_content)