from SRC.text_processing import clean_text
from SRC.skill_extractor import extract_skills


def parse_internship_description(description):

    # Step 1: Clean the description
    cleaned_description = clean_text(description)

    # Step 2: Extract required skills
    required_skills = extract_skills(cleaned_description)

    return required_skills


# Testing the function

internship_description = """
Associate, AI Engineer — Northern Trust Corp. (Pune / Maharashtra area; posted Oct 26, 2026)• Focus: Full-stack AI engineering at the intersection of app dev, data engineering, and applied AI.
• Key duties: Build end-to-end LLM apps (UI + backend + orchestration), enterprise RAG pipelines, multi-step agents, and automated LLM evaluation (accuracy, hallucination, grounding).
• Stack: Python, React, Postgres, Databricks (Spark/Delta), Azure AI Foundry, LangChain / LangGraph / AutoGen, vector search.
• Apply: Northern Trust role listing on Shine
"""

skills = parse_internship_description(internship_description)

print("Internship Requirements:")
print(skills)