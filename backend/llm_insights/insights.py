import google.generativeai as genai

GEMINI_API_KEY = "AIzaSyA-Yhxt6m1KzgtHildTqBkDE3Pz27lcvuc"

genai.configure(api_key=GEMINI_API_KEY)
_model = genai.GenerativeModel("gemini-1.5-flash")


def generate_insight(profile: dict) -> str:
    """
    Generate a business-friendly AI insight paragraph about the dataset
    using Google Gemini 1.5 Flash.
    """
    try:
        prompt = f"""
You are a senior data analyst. A user has uploaded a dataset with the following profile:

- Rows: {profile.get('rows', 'N/A')}
- Columns: {profile.get('columns', 'N/A')}
- Numeric columns: {', '.join(profile.get('numeric_columns', [])) or 'None'}
- Categorical columns: {', '.join(profile.get('categorical_columns', [])) or 'None'}
- Date columns: {', '.join(profile.get('date_columns', [])) or 'None'}
- Missing values: {profile.get('missing_values', {})}
- KPIs: {profile.get('kpis', {})}

Write a concise (3-5 sentence) business insight summary in plain English.
Mention specific column names and numbers. Highlight any concerns about data quality.
Suggest 1-2 actionable next steps for the business.
"""
        response = _model.generate_content(prompt)
        return response.text.strip()

    except Exception as e:
        return f"AI insight unavailable: {str(e)}"