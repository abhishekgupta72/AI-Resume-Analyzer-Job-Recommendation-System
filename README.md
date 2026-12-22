# AI Resume Analyzer and Job Recommendation System

## Features
- PDF and DOCX resume text extraction
- Rule-based technical skill identification
- Hybrid job ranking using TF-IDF cosine similarity (60%) and required-skill coverage (40%)
- Top job recommendations with matched and not-detected skills
- Streamlit dashboard and downloadable summary

## Setup
1. Install Python 3.10 or newer.
2. Create and activate a virtual environment.
3. Install dependencies:
   `pip install -r requirements.txt`
4. Run:
   `streamlit run app.py`

## Project structure
- `app.py`: Streamlit user interface
- `src/resume_parser.py`: PDF/DOCX extraction
- `src/analyzer.py`: skill extraction and job matching
- `data/jobs_dataset.csv`: sample job dataset
- `reports/report_template.md`: report writing template

## Dataset
The included dataset is a small, manually curated demonstration dataset. For a stronger evaluation, expand it with verified job descriptions and cite the dataset source in your final report.

## Important limitations
- Scanned/image-only PDFs require OCR and are not processed by this version.
- Skill detection uses a transparent dictionary and may miss synonyms or infer context incorrectly.
- TF-IDF is lexical similarity, not a transformer-based semantic model.
- A skill not detected in a resume is not proof that the candidate lacks it.
- The score is a prototype ranking signal, not a hiring decision or a validated prediction of employability.
- Do not upload sensitive personal resumes without permission. Avoid storing resumes unless necessary and obtain consent.

## Testing checklist
- [ ] Text-based PDF upload
- [ ] DOCX upload
- [ ] Invalid file upload
- [ ] Resume with no recognized skills
- [ ] Job ranking order and score range
- [ ] Download summary
- [ ] Test with at least five different sample resumes
