from SRC.resume_parser import extract_resume_text
from SRC.text_processing import clean_text
from SRC.skill_extractor import extract_skills
from SRC.skill_gap_analyzer import analyze_skill_gap


# STEP 1: Extract resume text

resume_text = extract_resume_text("DATA/resumes/sample_resume.pdf")


# STEP 2: Clean resume text

cleaned_text = clean_text(resume_text)


# STEP 3: Extract resume skills

resume_skills = extract_skills(cleaned_text)


# STEP 4: Define internship requirements

required_skills = [
    "python",
    "machine learning",
    "sql",
    "deep learning",
    "numpy",
    "pandas"
]


# STEP 5: Analyse skill gap

matched, missing, percentage = analyze_skill_gap(
    resume_skills,
    required_skills
)


# STEP 6: Display results

print("\n========== SKILLBRIDGE ==========")

print("\nStudent Skills:")
print(resume_skills)

print("\nRequired Internship Skills:")
print(required_skills)

print("\nMatched Skills:")
print(matched)

print("\nMissing Skills:")
print(missing)

print("\nSkill Match Percentage:")
print(round(percentage, 2), "%")

print("\n=====================================")