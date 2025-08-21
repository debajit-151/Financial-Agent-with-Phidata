import os
from dotenv import load_dotenv

# ✅ Must be imported and configured early
import google.generativeai as genai

from phi.agent import Agent
from phi.model.google import Gemini

# Load environment variables from .env
load_dotenv()

# ✅ Get the key early and configure it
google_api_key = os.getenv("GOOGLE_API_KEY")
if not google_api_key:
    raise ValueError("GOOGLE_API_KEY is not set in .env")

# ✅ Properly configure Gemini SDK before instantiating model
genai.configure(api_key=google_api_key)

# ✅ Now it's safe to initialize the Gemini model
gemini_model = Gemini(
    id="gemini-1.5-flash",  # or gemini-1.5-pro
    api_key=google_api_key
)

# Create your financial agent
financial_agent = Agent(
    name="Financial Agent",
    model=gemini_model,
    instructions=[
        "You are an expert financial analysis assistant.",
        "You help users analyze stock trends, generate financial insights, and provide reports."
    ]
)
