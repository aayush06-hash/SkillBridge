def analyze_skill_gap(resume_skills, required_skills):

    matched_skills = []
    missing_skills = []

    # Convert resume dictionary into a flat list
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

    # Convert required skills dictionary into a flat list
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

    # Compare skills
    for skill in required_skills:

        if skill in resume_skills:
            matched_skills.append(skill)

        else:
            missing_skills.append(skill)

    # Calculate percentage
    if len(required_skills) > 0:
        match_percentage = (
            len(matched_skills) / len(required_skills)
        ) * 100

    else:
        match_percentage = 0

    return matched_skills, missing_skills, match_percentage