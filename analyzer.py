import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

SKILL_DICTIONARY = {
    "python": ["python"], "java": ["java"], "javascript": ["javascript", "js"],
    "sql": ["sql"], "mysql": ["mysql"], "postgresql": ["postgresql", "postgres"],
    "html": ["html"], "css": ["css"], "react": ["react", "react.js"],
    "node.js": ["node.js", "nodejs"], "flask": ["flask"], "django": ["django"],
    "rest api": ["rest api", "restful api"], "git": ["git", "github"],
    "oop": ["oop", "object oriented programming"], "pandas": ["pandas"],
    "numpy": ["numpy"], "scikit-learn": ["scikit-learn", "sklearn"],
    "machine learning": ["machine learning", "ml"], "deep learning": ["deep learning"],
    "tensorflow": ["tensorflow", "keras"], "pytorch": ["pytorch"],
    "nlp": ["nlp", "natural language processing"], "opencv": ["opencv", "open cv"],
    "streamlit": ["streamlit"], "power bi": ["power bi", "powerbi"],
    "excel": ["excel", "microsoft excel"], "statistics": ["statistics", "statistical analysis"],
    "data visualization": ["data visualization", "data visualisation"],
    "docker": ["docker"], "kubernetes": ["kubernetes"], "aws": ["aws", "amazon web services"],
    "linux": ["linux"], "ci/cd": ["ci/cd", "continuous integration", "continuous deployment"],
    "selenium": ["selenium"], "pytest": ["pytest"], "api testing": ["api testing"],
    "networking": ["networking", "computer networks"], "siem": ["siem"],
    "vulnerability assessment": ["vulnerability assessment"], "llm": ["llm", "large language model"],
    "prompt engineering": ["prompt engineering"], "vector database": ["vector database", "vector db"],
    "etl": ["etl"], "data modeling": ["data modeling", "data modelling"], "dax": ["dax"]
}

COMMON_SKILLS = ["Python", "SQL", "Git", "Communication", "Problem Solving", "Pandas", "JavaScript"]

def _contains_term(text: str, term: str) -> bool:
    pattern = r"(?<![a-z0-9])" + re.escape(term.lower()) + r"(?![a-z0-9])"
    return re.search(pattern, text.lower()) is not None

def extract_skills(text: str) -> set[str]:
    found = set()
    for canonical, aliases in SKILL_DICTIONARY.items():
        if any(_contains_term(text, alias) for alias in aliases):
            found.add(canonical)
    return found

def analyze_resume(text: str) -> dict:
    skills = extract_skills(text)
    email_match = re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text)
    phone_match = re.search(r"(?:\+?\d[\d\s().-]{8,}\d)", text)
    lower = text.lower()
    return {
        "skills": skills,
        "email": email_match.group(0) if email_match else None,
        "phone": phone_match.group(0) if phone_match else None,
        "has_projects": "project" in lower or "projects" in lower,
        "missing_common": [s for s in COMMON_SKILLS if s.lower() not in {x.lower() for x in skills}][:5]
    }

def recommend_jobs(resume_text: str, resume_skills: set[str], jobs):
    job_docs = (jobs["job_title"].fillna("") + " " +
                jobs["required_skills"].fillna("") + " " +
                jobs["description"].fillna("")).tolist()
    corpus = [resume_text] + job_docs
    matrix = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), max_features=12000).fit_transform(corpus)
    text_scores = cosine_similarity(matrix[0:1], matrix[1:]).flatten()

    rows = []
    for idx, (_, job) in enumerate(jobs.iterrows()):
        required = {s.strip().lower() for s in str(job["required_skills"]).split(",") if s.strip()}
        matched = sorted(resume_skills.intersection(required))
        missing = sorted(required - resume_skills)
        skill_score = len(matched) / max(len(required), 1)
        # Hybrid score: semantic-ish lexical similarity plus transparent skill coverage.
        final_score = (0.60 * float(text_scores[idx]) + 0.40 * skill_score) * 100
        rows.append({
            **job.to_dict(),
            "match_score": round(final_score, 2),
            "skill_match": round(skill_score * 100, 2),
            "matched_skills": ", ".join(matched),
            "missing_skills": ", ".join(missing)
        })
    return __import__("pandas").DataFrame(rows).sort_values("match_score", ascending=False).reset_index(drop=True)
