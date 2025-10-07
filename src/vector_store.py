from langchain.text_splitter import CharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.document_loaders.csv_loader import CSVLoader
from langchain_huggingface import HuggingFaceEmbeddings

from dotenv import load_dotenv
load_dotenv()

class VectorStoreBuilder:
    #Persist directory is the directory where the vector store will be saved.
    #This will be the path where you will get saved.Basically, it will create a folder inside your root directory.
    #By default it is chroma_db
    #CSV path is the path where the processed CSV file is present.
    #Embedding model is the model that will be used to create the embeddings.
    #By default it is all-MiniLM-L6-v2
    def __init__(self,csv_path:str,persist_dir:str="chroma_db"):
        self.csv_path = csv_path
        self.persist_dir = persist_dir
        self.embedding = HuggingFaceEmbeddings(model_name = "all-MiniLM-L6-v2")

    #This function will create the vector store and save it to the persist directory.
    #loader will load the CSV file.
    #splitter will split the documents into chunks of 1000 characters with an overlap of 0.
    #db will create the vector store and save it to the persist directory.
    def build_and_save_vectorstore(self):
        loader = CSVLoader(
            file_path=self.csv_path,
            encoding='utf-8',
            metadata_columns=[]
        )

        data = loader.load()

        splitter = CharacterTextSplitter(chunk_size=1000,chunk_overlap=0)
        texts = splitter.split_documents(data)

        db = Chroma.from_documents(texts,self.embedding,persist_directory=self.persist_dir)
        db.persist()

    def load_vector_store(self):
        return Chroma(persist_directory=self.persist_dir,embedding_function=self.embedding)


