import re

# Standard skill names and their aliases
skills_by_category = {

    "Programming Languages": {
        "python": ["python"],
        "java": ["java"],
        "c++": ["c++"],
        "c#": ["c#"],
        "javascript": ["javascript", "js"],
        "typescript": ["typescript", "ts"],
        "r": ["r"],
        "go": ["go", "golang"],
        "rust": ["rust"],
        "php": ["php"]
    },

    "Machine Learning and AI": {
        "machine learning": ["machine learning", "ml"],
        "deep learning": ["deep learning", "dl"],
        "artificial intelligence": ["artificial intelligence", "ai"],
        "supervised learning": ["supervised learning"],
        "unsupervised learning": ["unsupervised learning"],
        "reinforcement learning": ["reinforcement learning"],
        "predictive modeling": ["predictive modeling"],
        "feature engineering": ["feature engineering"],
        "oracle automl": ["oracle automl"],
        "oracle ads sdk": ["oracle ads sdk", "oracle ads sdks"]
    },

    "Python Libraries": {
        "pandas": ["pandas"],
        "numpy": ["numpy"],
        "scikit-learn": ["scikit-learn", "sklearn"],
        "tensorflow": ["tensorflow"],
        "pytorch": ["pytorch"],
        "keras": ["keras"],
        "scipy": ["scipy"],
        "matplotlib": ["matplotlib"],
        "seaborn": ["seaborn"]
    },

    "Generative AI and LLMs": {
        "generative ai": ["generative ai", "genai"],
        "large language models": [
            "large language models",
            "large language model",
            "llms",
            "llm"
        ],
        "gpt": ["gpt", "gpt-4", "gpt-4o"],
        "prompt engineering": ["prompt engineering"],
        "fine-tuning": ["fine tuning", "fine-tuning"],
        "openai api": ["openai api"],
        "llm evaluation": ["llm evaluation"],
        "langsmith": ["langsmith"],
        "hallucination detection": ["hallucination detection"]
    },

    "Natural Language Processing": {
        "natural language processing": [
            "natural language processing", "nlp"
        ],
        "nltk": ["nltk"],
        "spacy": ["spacy"],
        "tokenization": ["tokenization"],
        "sentiment analysis": ["sentiment analysis"],
        "word embeddings": ["word embeddings"],
        "transformers": ["transformers"],
        "hugging face": ["hugging face", "huggingface"]
    },

    "RAG and Agentic AI": {
        "retrieval augmented generation": [
            "retrieval augmented generation", "rag"
        ],
        "langchain": ["langchain"],
        "langgraph": ["langgraph"],
        "autogen": ["autogen", "auto gen"],
        "llamaindex": ["llamaindex", "llama index"],
        "agentic ai": ["agentic ai"],
        "ai agents": ["ai agents"],
        "multi-agent systems": ["multi-agent systems"],
        "vector search": ["vector search"],
        "semantic search": ["semantic search"],
        "knowledge graphs": ["knowledge graphs"]
    },

    "Computer Vision": {
        "computer vision": ["computer vision"],
        "opencv": ["opencv", "open cv"],
        "image processing": ["image processing"],
        "image classification": ["image classification"],
        "object detection": ["object detection"],
        "cnn": ["cnn", "convolutional neural networks"],
        "yolo": ["yolo"]
    },

    "Data Science and Analytics": {
        "data analysis": ["data analysis"],
        "data visualization": ["data visualization"],
        "statistical analysis": ["statistical analysis"],
        "statistics": ["statistics"],
        "data preprocessing": ["data preprocessing"],
        "exploratory data analysis": [
            "exploratory data analysis", "eda"
        ],
        "data structures": ["data structures"]
    },

    "Data Engineering and Big Data": {
        "apache spark": ["apache spark", "spark"],
        "pyspark": ["pyspark", "python spark"],
        "databricks": ["databricks"],
        "delta lake": ["delta lake"],
        "apache kafka": ["apache kafka", "kafka"],
        "data pipelines": ["data pipelines"],
        "etl": ["etl"],
        "elt": ["elt"],
        "data warehousing": ["data warehousing"],
        "big data": ["big data"]
    },

    "Databases": {
        "sql": ["sql"],
        "mysql": ["mysql"],
        "postgresql": ["postgresql", "postgres", "postgre sql"],
        "mongodb": ["mongodb", "mongo db"],
        "sqlite": ["sqlite"],
        "redis": ["redis"],
        "nosql": ["nosql", "no sql"]
    },

    "Vector Databases": {
        "faiss": ["faiss"],
        "pinecone": ["pinecone"],
        "chromadb": ["chromadb", "chroma db"],
        "weaviate": ["weaviate"],
        "milvus": ["milvus"],
        "vector databases": ["vector databases", "vector database"]
    },

    "Backend Development and APIs": {
        "fastapi": ["fastapi", "fast api"],
        "flask": ["flask"],
        "django": ["django"],
        "rest api": ["rest api", "rest apis", "restful api"],
        "graphql": ["graphql"],
        "backend development": ["backend development"],
        "jersey": ["jersey", "jersey framework"],
        "oracle integration cloud": [
            "oracle integration cloud",
            "oic"
        ],
    },

    "Frontend Development": {
        "html": ["html"],
        "css": ["css"],
        "react": ["react", "reactjs", "react.js"],
        "next.js": ["next.js", "nextjs"],
        "streamlit": ["streamlit"],
        "frontend development": ["frontend development"]
    },

    "Cloud Computing": {
        "aws": ["aws", "amazon web services"],
        "azure": ["azure", "microsoft azure"],
        "google cloud": ["google cloud", "gcp"],
        "azure ai foundry": ["azure ai foundry"],
        "cloud computing": ["cloud computing"],
        "cloud deployment": ["cloud deployment"]
    },

    "MLOps and LLMOps": {
        "mlops": ["mlops"],
        "llmops": ["llmops"],
        "docker": ["docker"],
        "kubernetes": ["kubernetes", "k8s"],
        "mlflow": ["mlflow"],
        "model deployment": ["model deployment"],
        "model monitoring": ["model monitoring"],
        "ci/cd": ["ci/cd"],
        "continuous integration": ["continuous integration"],
        "continuous deployment": ["continuous deployment"]
    },

    "Developer Tools": {
        "git": ["git"],
        "github": ["github"],
        "jupyter notebook": ["jupyter notebook", "jupyter"],
        "linux": ["linux"],
        "visual studio code": ["visual studio code", "vscode"],
        "postman": ["postman"],
        "maven": ["maven"],
        "junit": ["junit"],
    }
}


def extract_skills(text):

    text = text.lower()

    extracted_skills = {}

    for category, skills in skills_by_category.items():

        category_skills = []

        for standard_skill, aliases in skills.items():

            for alias in aliases:

                pattern = (
                    r"(?<![a-z0-9])"
                    + re.escape(alias)
                    + r"(?![a-z0-9])"
                )

                if re.search(pattern, text):

                    category_skills.append(standard_skill)

                    break

        if category_skills:

            extracted_skills[category] = category_skills

    return extracted_skills


if __name__ == "__main__":

    sample_text = """
    I have used LangSmith for evaluating and monitoring LLM applications.
    """

    print(extract_skills(sample_text))

    skills = extract_skills(sample_text)

    print("Extracted Skills:")

    for category, category_skills in skills.items():

        print(f"{category}: {category_skills}")

    total_skills = sum(
        len(category_skills)
        for category_skills in skills.values()
    )

    print("\nTotal Skills Found:", total_skills)