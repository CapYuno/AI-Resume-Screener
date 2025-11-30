# AI Resume Screener

An intelligent resume screening application that automates candidate evaluation using AI. Built with Streamlit and Google's Gemini API, this tool helps recruiters efficiently screen candidates, generate fit scores, and create personalized outreach materials.

## Features

- 📊 **Automated Candidate Scoring** - AI-powered evaluation based on job requirements
- 🎯 **Smart Filtering** - Filter by experience, location, and required skills
- 📧 **Outreach Generation** - Automatically creates personalized email templates
- 📞 **Call Scripts** - Generates tailored call scripts for each candidate
- 📈 **Batch Processing** - Screen multiple candidates simultaneously
- 💾 **Export Results** - Download comprehensive screening results as CSV

## Prerequisites

- Python 3.8 or higher
- Google Gemini API key ([Get one here](https://makersuite.google.com/app/apikey))

## Installation

1. Clone the repository:
```bash
git clone https://github.com/CapYuno/AI-Resume-Screener.git
cd AI-Resume-Screener
```

2. Create a virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up your API key:
Create a `.env` file in the project root:
```
GEMINI_API_KEY=your_api_key_here
```

## Usage

1. Start the application:
```bash
streamlit run app.py
```

2. Open your browser to `http://localhost:8501`

3. **Configure Job Requirements:**
   - Paste the job description in the sidebar
   - Set minimum years of experience
   - Add location keywords (comma-separated)
   - Specify must-have and nice-to-have skills

4. **Upload Candidates:**
   - Upload a CSV file with candidate information
   - Required columns: `name`, `email`, `current_title`, `location`, `years_experience`, `skills`, `work_history`

5. **Run Screening:**
   - Click "Run Screening" to analyze candidates
   - Review fit scores, tags, and AI-generated summaries
   - Download results or view detailed outreach materials

## CSV Format

Your candidate CSV should include the following columns:

| Column | Description | Example |
|--------|-------------|---------|
| `name` | Candidate's full name | John Doe |
| `email` | Contact email | john.doe@email.com |
| `current_title` | Current job title | Sales Development Representative |
| `location` | Geographic location | Buenos Aires, Argentina |
| `years_experience` | Years of relevant experience | 3 |
| `skills` | Comma-separated skills | cold calling, CRM, English |
| `work_history` | Brief work history | Worked at Company X as SDR... |

A sample CSV file is included in `data/candidates_sample.csv`.

## How It Works

1. **Pre-filtering** - Candidates are filtered based on minimum requirements (experience, location, must-have skills)
2. **AI Evaluation** - Each candidate is evaluated using Google's Gemini API
3. **Scoring** - Candidates receive a fit score (0-100) based on job alignment
4. **Content Generation** - Personalized outreach emails and call scripts are created
5. **Results** - View, filter, and export screening results

## Project Structure

```
AI-Resume-Screener/
├── app.py              # Main Streamlit application
├── screening.py        # Core screening logic
├── prompts.py          # AI prompt templates
├── list_models.py      # Gemini model utility
├── requirements.txt    # Python dependencies
├── data/
│   └── candidates_sample.csv  # Sample candidate data
└── .env               # API keys (not tracked in git)
```

## Technologies Used

- **[Streamlit](https://streamlit.io/)** - Web application framework
- **[Google Gemini API](https://ai.google.dev/)** - AI-powered candidate evaluation
- **[Pandas](https://pandas.pydata.org/)** - Data processing
- **[Python-dotenv](https://pypi.org/project/python-dotenv/)** - Environment variable management

## Contributing

Contributions are welcome! Feel free to open issues or submit pull requests.

## License

This project is open source and available under the MIT License.

## Author

**Hassan Nawaz** - Built as a demonstration of scalable, AI-powered candidate screening.

---

*Note: This tool is designed to assist recruiters in the screening process. Final hiring decisions should always involve human judgment and comply with applicable employment laws.*
