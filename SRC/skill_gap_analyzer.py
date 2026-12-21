def analyze_skill_gap(resume_skills, required_skills):

    matched_skills = []
    missing_skills = []

    # Convert resume skills into lowercase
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

    # Check every required skill
    for skill in required_skills:

        if skill.lower() in resume_skills:
            matched_skills.append(skill)

        else:
            missing_skills.append(skill)

    # Calculate match percentage
    if len(required_skills) > 0:

        match_percentage = (
            len(matched_skills) / len(required_skills)
        ) * 100

    else:
        match_percentage = 0

    return matched_skills, missing_skills, match_percentage


# Testing our function

resume_skills = {
    "Programming Languages": [
        "python",
        "java"
    ],

    "Python Libraries": [
        "pandas",
        "numpy"
    ],

    "Databases and Web": [
        "sql"
    ]
}

required_skills = [
    "python",
    "machine learning",
    "sql",
    "deep learning",
    "numpy"
]

matched, missing, percentage = analyze_skill_gap(
    resume_skills, required_skills
)

print("========== SKILL GAP ANALYSIS ==========")

print("\nMatched Skills:")
print(matched)

print("\nMissing Skills:")
print(missing)

print("\nSkill Match Percentage:")
print(percentage, "%")

print("\n========================================")