# app.py
import os
from utils.text_extraction import extract_text
from utils.preprocessing import clean_text
from utils.similarity import rank_resumes_tfidf

def load_resumes_text(resume_folder='resumes'):
    files = [os.path.join(resume_folder, f) for f in os.listdir(resume_folder) if not f.startswith('.')]
    texts = []
    names = []
    for f in files:
        try:
            txt = extract_text(f)
            texts.append(clean_text(txt))
            names.append(os.path.basename(f))
        except Exception as e:
            print(f"Failed to read {f}: {e}")
    return names, texts

def main():
    # Read job description
    if not os.path.exists('job_desc.txt'):
        print("Please create job_desc.txt with the job description.")
        return
    job_desc = open('job_desc.txt', encoding='utf-8').read()
    job_desc_clean = clean_text(job_desc)

    names, texts = load_resumes_text('resumes')
    if not texts:
        print("No resumes found in ./resumes — add PDF/DOCX files and try again.")
        return

    ranked, scores = rank_resumes_tfidf(job_desc_clean, texts)
    print("=== Ranking ===")
    for idx, score in ranked:
        print(f"{names[idx]} : {score:.4f}")

if __name__ == "__main__":
    main()
