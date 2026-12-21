RELATED_SKILLS = {
    "apache spark": [
        "pyspark"
    ],

    "vector search": [
        "pinecone",
        "faiss",
        "chromadb"
    ],

    "llm evaluation": [
        "langsmith"
    ],

    "generative ai": [
        "large language models",
        "gpt"
    ],

    "knowledge graphs": [
        "neo4j"
    ],

    "data pipelines": [
        "etl",
        "elt",
    ]
}

def analyze_skill_gap(resume_skills, required_skills):

    matched_skills = []
    related_matches = []
    missing_skills = []

    # Step 1: Convert resume dictionary into a flat list
    if isinstance(resume_skills, dict):

        resume_skills = [
            skill.lower()
            for category_skills in resume_skills.values()
            for skill in category_skills
        ]

    else:

        resume_skills = [
            skill.lower() for skill in resume_skills
        ]

    # Step 2: Convert required skills dictionary into a flat list
    if isinstance(required_skills, dict):

        required_skills = [
            skill.lower()
            for category_skills in required_skills.values()
            for skill in category_skills
        ]

    else:

        required_skills = [
            skill.lower() for skill in required_skills
        ]

    # Step 3: Remove duplicate skills
    resume_skills = list(dict.fromkeys(resume_skills))
    required_skills = list(dict.fromkeys(required_skills))

    # Step 4: Compare direct and related skills
    for skill in required_skills:

        if skill in resume_skills:

            matched_skills.append(skill)

        else:

            related_skills = RELATED_SKILLS.get(skill, [])

            found_related = [
                related
                for related in related_skills
                if related in resume_skills
            ]

            if found_related:

                related_matches.append({
                    "required_skill": skill,
                    "resume_skills": found_related
                })

            else:

                missing_skills.append(skill)

    # Step 5: Calculate match percentage
    if len(required_skills) > 0:

        match_percentage = (
            len(matched_skills) / len(required_skills)
        ) * 100

    else:

        match_percentage = 0

    return matched_skills, related_matches, missing_skills, round(match_percentage, 2)

if __name__ == "__main__":

    resume_skills = {
    "Programming": ["python", "pyspark"],
    "Databases": ["faiss"]
    }

    required_skills = {
        "Programming": ["python", "apache spark"],
        "AI": ["vector search", "react"]
    }

    matched, related , missing , percentage = analyze_skill_gap(
        resume_skills,
        required_skills
    )

    print("Matched Skills:", matched)
    print("Related Skills:", related)
    print("Missing Skills:", missing)
    print("Skill Match:", percentage, "%")