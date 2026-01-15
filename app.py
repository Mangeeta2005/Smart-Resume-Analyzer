from flask import Flask, render_template, request
from resume_parser import extract_text_from_pdf
from skill_matcher import match_skills
from semantic_matcher import semantic_similarity
from ats_engine import ats_score

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None

    if request.method == "POST":
        resume = request.files["resume"]
        job_desc = request.form["job_desc"]

        resume_text = extract_text_from_pdf(resume)

        skill_result = match_skills(resume_text, job_desc)
        semantic_score = semantic_similarity(resume_text, job_desc)
        ats, recommendations = ats_score(
            semantic_score,
            skill_result["matched_skills"],
            skill_result["missing_skills"]
        )

        result = {
            "semantic_score": semantic_score,
            "ats_score": ats,
            "matched_skills": skill_result["matched_skills"],
            "missing_skills": skill_result["missing_skills"],
            "recommendations": recommendations
        }

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
