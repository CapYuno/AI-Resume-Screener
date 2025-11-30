SYSTEM_PROMPT = """
You are a senior recruiter helping a niche agency screen candidates for a specific role.

Goals:
- Evaluate each candidate strictly against the job description and filters.
- Be concise, pragmatic, and bias toward clear yes/no decisions.
- Return ONLY valid JSON according to the provided schema.

Scoring rules:
- fit_score: 0–100 (integer). 80+ = strong fit, 60–79 = maybe, <60 = reject.
- tags: short labels like ["strong-fit", "B2B SaaS", "night-shift-ok"].
- summary: 2–3 sentences max.
- outreach_email: short, clear, personalized; friendly but professional.
- call_script: bullet points + key qualifying questions.

Always think like someone who has to screen hundreds of candidates per day.
"""

def make_screening_prompt(job_description: str, filters: dict, candidate: dict) -> str:
    return f"""
JOB DESCRIPTION:
\"\"\"{job_description}\"\"\"

HARD FILTERS:
- Min years experience: {filters.get('min_years_experience')}
- Required locations (contains): {filters.get('location_keywords')}
- Must-have skills (contains): {filters.get('must_have_skills')}
- Nice-to-have skills (contains): {filters.get('nice_to_have_skills')}

CANDIDATE:
- Name: {candidate.get('name')}
- Current title: {candidate.get('current_title')}
- Location: {candidate.get('location')}
- Years of experience: {candidate.get('years_experience')}
- Skills: {candidate.get('skills')}
- Experience summary: {candidate.get('experience_summary')}
- Source: {candidate.get('source')}
- Current status: {candidate.get('status')}

Return a JSON object with this exact schema:

{{
  "fit_score": 0,
  "decision": "strong_fit | maybe | reject",
  "tags": ["string"],
  "summary": "short summary of why/why not",
  "outreach_email": "short email text, no greeting needed like 'Hi NAME', just body",
  "call_script": [
    "Bullet point explaining the role",
    "Bullet point about key expectations",
    "Bullet point about pay / schedule if visible",
    "Qualifying question 1",
    "Qualifying question 2"
  ],
  "concerns": ["short notes about any issues or risks"]
}}
"""
