import google.generativeai as genai
import os

from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure Gemini API
genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

# Load Gemini model
model = genai.GenerativeModel(
    "gemini-1.5-flash"
)


def generate_summary(query, papers):

    evidence_text = ""

    for paper in papers[:3]:

        evidence_text += f"""
        Title: {paper['title']}

        Abstract:
        {paper['abstract']}
        """

    prompt = f"""
    You are a biomedical AI research assistant.

    Analyze the biomedical evidence below.

    Query:
    {query}

    Evidence:
    {evidence_text}

    Generate:
    1. Scientific summary
    2. Key findings
    3. Biomedical significance
    4. Potential limitations

    Keep response concise and scientific.
    """

    response = model.generate_content(prompt)

    return response.text