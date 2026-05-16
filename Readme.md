# 🤖 AI Resume Screener & Job Match Analyser

A full-stack AI-powered web application that analyses your resume against any job description and gives you an instant match score, skill gap analysis, keyword suggestions, and tailored rewrite tips — built with Python (Flask) and the Groq AI API (free).

![Python](https://img.shields.io/badge/Python-3.8+-blue?style=flat-square&logo=python)
![Flask](https://img.shields.io/badge/Flask-3.x-black?style=flat-square&logo=flask)
![Groq](https://img.shields.io/badge/Groq-LLaMA_3.3_70B-orange?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

---

## 📸 What It Does

Paste your resume (or upload a PDF) and a job description → click **Analyse Match** → instantly get:

| Output                  | Description                                          |
|-------------------------|----------------------------------------------------  |
| 🎯 **Match Score**      | 0–100 score with colour coding (green/amber/red)    |
| ✅ **Strong Matches**   | Skills and experience already aligned with the role |
| ❌ **Skill Gaps**       | What's missing that the employer is looking for     |
| 🏷️ **Keywords to Add**  | ATS-friendly keywords from the JD not in your CV    |
| ✏️ **Rewrite Tips**     | Section-by-section advice to improve your resume    |

---

## 🛠️ Tech Stack

| Layer       | Technology                             |
|-------      |-----------                             |
| Backend     | Python 3, Flask                        |
| AI Model    | LLaMA 3.3 70B via Groq API (free tier) |
| PDF Parsing | pypdf                                  |
| Frontend    | HTML5, CSS3, Vanilla JavaScript        |
| Config      | python-dotenv                          |

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- A free Groq API key (see below)
- Git installed

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/resume-screener.git
cd resume-screener
```

### 2. Create a Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate it
# On Mac/Linux:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install flask groq pypdf python-dotenv
```

### 4. Get Your Free Groq API Key

1. Go to [console.groq.com](https://console.groq.com)
2. Sign up with your Google or GitHub account (free, no credit card)
3. Click **API Keys** → **Create API Key**
4. Copy the key

### 5. Set Up Environment Variables

Create a `.env` file in the root of the project:

```bash
echo "GROQ_API_KEY=your-actual-key-here" > .env
```

Or create the file manually and add:

```
GROQ_API_KEY=your-actual-key-here
```

### 6. Run the App

```bash
python app.py
```

Open your browser and go to: **http://127.0.0.1:5000**

---

## 📁 Project Structure

```
resume-screener/
│
├── app.py                  # Flask backend — all server logic
├── templates/
│   └── index.html          # Frontend UI (HTML + JS)
├── static/
│   └── style.css           # Styling
├── .env                    # Your API key (NOT committed)
├── .gitignore              # Tells Git to ignore .env, venv, etc.
└── README.md               # This file
```

---

## 🧠 How It Works

```
User inputs resume + job description
        ↓
Flask receives the POST request (/analyse)
        ↓
PDF parsed (if uploaded) using pypdf
        ↓
Resume text + JD sent to Groq API (LLaMA 3.3 70B model)
        ↓
AI responds with structured JSON analysis
        ↓
Flask returns JSON → JavaScript renders results on page
```

---

## 💡 Key Features

- **PDF upload support** — drag and drop or select a PDF resume
- **Text paste fallback** — paste resume text directly if no PDF
- **Structured AI output** — uses prompt engineering to force clean JSON responses
- **Responsive UI** — works on mobile and desktop
- **Error handling** — graceful messages for API failures or bad input
- **Zero cost** — Groq's free tier is generous enough for hundreds of analyses

---

## 🔧 Customisation

**Change the AI model** — edit `app.py` line with `model=`:
```python
model="llama-3.3-70b-versatile"   # Default — best quality
model="llama3-8b-8192"            # Faster, smaller
model="mixtral-8x7b-32768"        # Longer context window
```

**Adjust response creativity** — change `temperature`:
```python
temperature=0.2   # More consistent/predictable (recommended)
temperature=0.7   # More creative/varied
```

---

## 🐛 Troubleshooting

| Problem | Fix |
|---------|-----|
| `ModuleNotFoundError` | Run `pip install flask groq pypdf python-dotenv` |
| `AuthenticationError` | Check your `.env` file has the correct key |
| PDF text is empty | Some scanned PDFs have no extractable text — paste manually |
| Port already in use | Change port: `app.run(debug=True, port=5001)` |
| JSON parse error | Groq occasionally adds markdown — the code strips it automatically |

---

## 🗺️ Roadmap (Future Features)

- [ ] Save and compare multiple job analyses
- [ ] Cover letter generator from analysis results
- [ ] Batch mode — analyse against 5 JDs at once and rank them
- [ ] Export results as PDF report
- [ ] User accounts with history

---

## 📄 License

This project is open source under the [MIT License](LICENSE).

---

## 👩‍💻 Author

**Shraddha Raval**
MSc Artificial Intelligence — Heriot-Watt University, Edinburgh

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-blue?style=flat-square&logo=linkedin)](https://linkedin.com/in/YOUR_PROFILE)
[![GitHub](https://img.shields.io/badge/GitHub-Follow-black?style=flat-square&logo=github)](https://github.com/YOUR_USERNAME)
