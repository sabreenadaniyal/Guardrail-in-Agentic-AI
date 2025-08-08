from agents import AsyncOpenAI, OpenAIChatCompletionsModel, RunConfig
from dotenv import load_dotenv
import os

# 🌱 Load environment variables
load_dotenv()

# 🔐 Get API Key
gemini_api_key = os.getenv("Gemini_API_KEY")

# Check if the API key is present; if not, raise an error
if not gemini_api_key:
    raise ValueError("GEMINI_API_KEY is not set. Please ensure it is defined in your .env file.")

# 🤖 External Client Setup
external_client = AsyncOpenAI(
    api_key = gemini_api_key,
    base_url = "https://generativelanguage.googleapis.com/v1beta/openai/"
)

# 🧠 Model Configuration
model = OpenAIChatCompletionsModel(
    model = "gemini-2.0-flash",
    openai_client = external_client
)

# ⚙️ Run Configuration
config = RunConfig(
    model = model,
    model_provider = external_client
)
