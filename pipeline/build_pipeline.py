# This pipline is used to build the vector store from the processed data
from dotenv import load_dotenv
from src.data_loader import AnimeDataLoader
from src.vector_store import VectorStoreBuilder
from utils.logger import get_logger
from utils.custom_exception import CustomException

load_dotenv()

logger = get_logger(__name__)

def main():
    try:
        logger.info("Starting to build pipeline...")
        #load and process the data
        #the processed data will be saved in a new csv file
        #the new csv file will be used to build the vector store
        #we are using the anime_with_synopsis.csv file as the input file because it contains the synopsis which is useful for generating recommendations
        #the processed file will be saved as anime_updated.csv
        #the processed file will contain only the necessary columns and will remove any duplicates or missing values
        #the processed file will be used to build the vector store
        #the vector store will be built using the Chroma vector store from langchain
        #the vector store will be persisted in the chroma_db directory
        loader = AnimeDataLoader("data/anime_with_synopsis.csv" , "data/anime_updated.csv")
        processed_csv = loader.load_and_process()

        logger.info("Data  loaded and processed...")

        vector_builder = VectorStoreBuilder(processed_csv)
        vector_builder.build_and_save_vectorstore()

        logger.info("Vector store Built sucesfully....")

        logger.info("Pipelien built sucesfuly....")
    except Exception as e:
            logger.error(f"Failed to execute pipeline {str(e)}")
            raise CustomException("Error during pipeline " , e)
    
if __name__=="__main__":
     main()
