from pymongo import MongoClient
# from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain.vectorstores import MongoDBAtlasVectorSearch
from langchain.document_loaders import DirectoryLoader
# from langchain_google_vertexai import VertexAIEmbeddings
# from sentence_transformers import SentenceTransformer
from langchain.embeddings import SentenceTransformerEmbeddings
# from langchain.llms import OpenAI
from langchain.chains import RetrievalQA
import gradio as gr
from gradio.themes.base import Base
from dotenv import load_dotenv
import os

load_dotenv()
MONGODB_URL = os.getenv('MONGODB_URL')
os.environ["GOOGLE_API_KEY"] = os.getenv('GEMINI_API_KEY')
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "question-answering-app.json"


client = MongoClient(MONGODB_URL)
dbName = "langchain_demo"
collectionName = "collection_of_text_blobs"
collection = client[dbName][collectionName]

loader = DirectoryLoader('./sample_files', glob='./*.txt', show_progress=True)
data = loader.load()

# embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
# embeddings = VertexAIEmbeddings(model_name="textembedding-gecko@001")
embeddings = SentenceTransformerEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

vectorSTore = MongoDBAtlasVectorSearch.from_documents(data, embeddings, collection=collection)