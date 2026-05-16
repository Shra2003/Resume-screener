import os
import json
from flask import Flask, render_template, request, jsonify
from groq import Groq  
import pypdf
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def extract_text_from_pdf(file):
    """Extract plain text from an uploaded PDF file."""
    reader = pypdf.PdfReader(file)
    text = ""
    for page in reader.pages:
        text += page.extract_text() + "\n"
    return text.strip()

def analyse_match(resume_text, job_description):
    """
    Send resume + JD to Groq and get back structured JSON analysis.
    """
    prompt = f"""
You are an expert recruiter and career coach. Analyse the candidate's resume against the job description.

RESUME:
{resume_text}

JOB DESCRIPTION:
{job_description}

Respond ONLY with a valid JSON object (no extra text, no markdown, no backticks) in exactly this format:
{{
  "match_score": 85,
  "match_summary": "Overall summary goes here.",
  "strong_matches": ["skill 1", "skill 2"],
  "skill_gaps": ["gap 1", "gap 2"],
  "rewrite_tips": [
    {{"section": "Experience", "tip": "Actionable advice here."}}
  ],
  "keywords_to_add": ["keyword 1", "keyword 2"]
}}

Be specific and actionable. Mention actual skills, tools, and experiences from both documents.
"""

    
    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",  # High-quality, fast open-weight model
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.2  
    )

    
    response_text = completion.choices[0].message.content.strip()

    if response_text.startswith("```"):
        response_text = response_text.replace("```json", "").replace("```", "").strip()

    return json.loads(response_text)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/analyse", methods=["POST"])
def analyse():
    job_description = request.form.get("job_description", "").strip()

    resume_text = ""
    if "resume_file" in request.files and request.files["resume_file"].filename:
        pdf_file = request.files["resume_file"]
        resume_text = extract_text_from_pdf(pdf_file)
    else:
        resume_text = request.form.get("resume_text", "").strip()

    if not resume_text:
        return jsonify({"error": "Please provide your resume (paste text or upload PDF)."}), 400
    if not job_description:
        return jsonify({"error": "Please paste the job description."}), 400
    if len(resume_text) < 100:
        return jsonify({"error": "Resume text seems too short. Please check your input."}), 400

    try:
        result = analyse_match(resume_text, job_description)
        return jsonify(result)
    except json.JSONDecodeError as e:
        return jsonify({"error": f"Could not parse AI response. Try again. ({str(e)})"}), 500
    except Exception as e:
        return jsonify({"error": f"Something went wrong: {str(e)}"}), 500

if __name__ == "__main__":
    app.run(debug=True)