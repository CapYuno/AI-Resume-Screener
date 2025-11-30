import json
import os
import google.generativeai as genai
import pandas as pd
from typing import List
from prompts import SYSTEM_PROMPT, make_screening_prompt

# Configure Gemini
# It will look for GOOGLE_API_KEY or GEMINI_API_KEY in env vars automatically if configured,
# but we can also set it explicitly if needed.
# For now, we'll assume the user sets GEMINI_API_KEY in .env and we load it.

def score_candidate(job_description: str, filters: dict, candidate: dict) -> dict:
    prompt = make_screening_prompt(job_description, filters, candidate)

    try:
        genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))
        model = genai.GenerativeModel(
            model_name="gemini-2.0-flash",
            system_instruction=SYSTEM_PROMPT,
            generation_config={"response_mime_type": "application/json"}
        )

        response = model.generate_content(prompt)
        
        raw = response.text
        
        # Strip markdown code blocks if present (Gemini sometimes adds them even with mime type set)
        if raw.startswith("```json"):
            raw = raw[7:]
        if raw.endswith("```"):
            raw = raw[:-3]
        
        data = json.loads(raw)
    except Exception as e:
        # simple fallback
        data = {
            "fit_score": 0,
            "decision": "reject",
            "tags": ["error"],
            "summary": f"Error processing candidate: {str(e)}",
            "outreach_email": "",
            "call_script": [],
            "concerns": ["Processing error."]
        }

    return data

def prefilter(df: pd.DataFrame, filters: dict) -> pd.DataFrame:
    out = df.copy()

    # years of experience
    if "min_years_experience" in filters:
        out = out[out["years_experience"] >= filters["min_years_experience"]]

    # location keywords
    if filters.get("location_keywords"):
        # Escape special characters if necessary, but simple join is usually fine for keywords
        pattern = "|".join(filters["location_keywords"])
        out = out[out["location"].str.contains(pattern, case=False, na=False)]

    return out

def run_screening(df: pd.DataFrame, job_description: str, filters: dict) -> pd.DataFrame:
    # Optional: Apply prefiltering to save tokens
    # df = prefilter(df, filters) 
    # User requested prefilter in section 4, but let's include it or just use the raw loop as per section 2.4 first.
    # The user instruction in 2.4 didn't include prefilter, but section 4 said "In run_screening (before loop)".
    # I will apply prefilter here as it's "cheap filtering" and good practice.
    
    filtered_df = prefilter(df, filters)
    
    results: List[dict] = []

    for _, row in filtered_df.iterrows():
        candidate = row.to_dict()
        scored = score_candidate(job_description, filters, candidate)
        combined = {**candidate, **scored}
        results.append(combined)

    return pd.DataFrame(results)
