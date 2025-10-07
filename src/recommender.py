from langchain.chains.retrieval import create_retrieval_chain
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_groq import ChatGroq
from src.prompt_template import get_anime_prompt

class AnimeRecommender:
    # Initialize the recommender with a retriever and LLM configuration
    # retriever: an instance of a retriever (e.g., from a vector store)
    # api_key: API key for the LLM service
    # model_name: name of the LLM model to use
    # The temperature is set to 0 for deterministic responses
    # The prompt template is fetched using get_anime_prompt function
    # The document chain is created to combine retrieved documents with the prompt
    # The retrieval chain combines the retriever with the document chain
    # The get_recommendation method takes a user query and returns a recommendation
    def __init__(self, retriever, api_key: str, model_name: str):
        self.llm = ChatGroq(api_key=api_key, model=model_name, temperature=0)
        self.prompt = get_anime_prompt()
        # Document chain to combine retrieved documents with prompt
        self.document_chain = create_stuff_documents_chain(
            llm=self.llm,
            prompt=self.prompt
        )
        # Retrieval + document chain combined
        self.retrieval_chain = create_retrieval_chain(
            retriever,
            self.document_chain
        )

    def get_recommendation(self, query: str):
        result = self.retrieval_chain.invoke({"input": query})
        return result["answer"]
