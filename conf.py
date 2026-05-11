import os
from dotenv import load_dotenv


load_dotenv()

api_secret_key = os.getenv("API_KEY")