# Project Report: AI Resume Analyzer and Job Recommendation System

> Replace every bracketed placeholder and insert screenshots captured from your working application before submitting the final PDF.

## 1. Introduction
[Describe the resume screening and job discovery problem.]

## 2. Problem Statement
[Explain why manual resume-to-job comparison can be time-consuming and inconsistent.]

## 3. Objectives
- Extract text from PDF/DOCX resumes.
- Identify skills using NLP-oriented text processing.
- Compare resume content with job descriptions.
- Rank suitable job roles using a hybrid similarity score.
- Show matched and not-detected skills to make recommendations explainable.

## 4. Technology Stack
Python, Streamlit, Pandas, Scikit-learn, TF-IDF, cosine similarity, PyMuPDF, python-docx, Plotly.

## 5. System Design
[Insert architecture diagram and explain upload, extraction, preprocessing, skill detection, scoring, and recommendation.]

## 6. Dataset Description
The starter dataset is `data/jobs_dataset.csv`. It contains job IDs, titles, categories, required skills, descriptions, experience levels, and locations. State the final number of records and document any external data sources added.

## 7. Methodology
The prototype calculates:
- Text similarity = cosine similarity between TF-IDF vectors for resume text and job document.
- Skill coverage = number of detected required skills divided by total required skills.
- Hybrid score = (0.60 × text similarity + 0.40 × skill coverage) × 100.

Explain that the weights are prototype design choices and have not been validated against hiring outcomes.

## 8. Implementation
[Explain each Python module and the Streamlit interface.]

## 9. Results and Screenshots
Insert screenshots of:
1. Home page / resume upload.
2. Resume insights and detected skills.
3. Top five job recommendations and match chart.
4. Detailed matched/missing skills for a selected job.
5. Downloaded analysis summary.

## 10. Testing
Add a test table with test case, input, expected result, actual result, and status. Include PDF, DOCX, invalid file, no-skill resume, and multiple job matches.

## 11. Limitations and Future Scope
Discuss scanned PDF OCR, broader skill ontology, semantic embeddings, multilingual resumes, improved evaluation, fairness checks, and privacy controls.

## 12. Conclusion
[Summarize what was built and what was learned.]

## 13. References
[List documentation, dataset sources, and learning resources actually used.]
