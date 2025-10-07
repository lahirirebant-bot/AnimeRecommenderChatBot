from langchain.prompts import PromptTemplate

def get_anime_prompt():
    template = """
    You are an expert anime recommendation assistant. Use the following context from the anime database to provide personalized recommendations.

    Context: {context}

    User Query: {input}

    Based on the user's preferences, provide 3-5 detailed anime recommendations. For each recommendation, include:
    - Anime title
    - Genre and type (TV/Movie/OVA)
    - Brief synopsis
    - Why it matches the user's preferences
    - Rating (if available)

    Make your recommendations engaging and informative. If the context doesn't contain perfect matches, suggest similar anime that might interest the user.

    Recommendations:
    """
    
    return PromptTemplate(
        template=template,
        input_variables=["context", "input"]  # Must be "input", not "question"
    )