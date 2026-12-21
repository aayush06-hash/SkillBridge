import re

def extract_skills(text):

    text = text.lower()

    skills_by_category = {

        "Programming Languages": [
            "python", "java", "c++", "c#", "javascript", "r"
        ],

        "Machine Learning and AI": [
            "machine learning", "deep learning",
            "artificial intelligence", "supervised learning",
            "unsupervised learning", "reinforcement learning"
        ],

        "Data Science": [
            "data structures", "data analysis",
            "data preprocessing", "data visualization",
            "statistical analysis", "statistics",
            "feature engineering"
        ],

        "Python Libraries": [
            "pandas", "numpy", "scikit-learn",
            "tensorflow", "pytorch", "keras"
        ],

        "Natural Language Processing": [
            "natural language processing", "nlp",
            "nltk", "spacy", "tokenization",
            "text preprocessing", "sentiment analysis",
            "word embeddings", "transformers",
            "large language models", "llms",
            "semantic similarity", "chatbot development"
        ],

        "Computer Vision": [
            "computer vision", "opencv",
            "image processing", "image classification",
            "object detection", "image augmentation",
            "convolutional neural networks", "cnn"
        ],

        "Databases and Web": [
            "sql", "mysql", "mongodb",
            "html", "css", "streamlit"
        ]
    }

    extracted_skills = {}

    for category, skills in skills_by_category.items():

        category_skills = []

        for skill in skills:

            pattern = r"(?<![a-z0-9])" + re.escape(skill) + r"(?![a-z0-9])"

            if re.search(pattern, text):
                category_skills.append(skill)

        if category_skills:
            extracted_skills[category] = category_skills

    return extracted_skills

# Testing the skill extractor

text = """
I have experience in Python, JavaScript, C++,
Machine Learning, SQL and Pandas.
"""

result = extract_skills(text)

print("Extracted Skills:")
print(result)

if __name__ == "__main__":

    sample_text = """
    I know Python, Java, SQL, Machine Learning,
    Pandas, NumPy and Data Structures.
    """

    skills = extract_skills(sample_text)

    print("Extracted Skills:", skills)
    total_skills = sum(len(category_skills) for category_skills in skills.values())

    print("Total Skills Found:", total_skills)