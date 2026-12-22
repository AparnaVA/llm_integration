
import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Get API key
api_key = os.getenv("GEMINI_API_KEY")

# Create Gemini client
client = genai.Client(api_key=api_key)

# Send prompt to Gemini
response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents="""We are hiring a Python Developer.

Required skills:
Python, Django, REST API, MySQL.

Experience: 2 years.
Location: Trivandrum.

Identify the technical skills mentioned
in this job description."""
)

# Print AI response
print(response.text)
