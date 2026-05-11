import os
from dotenv import load_dotenv


load_dotenv()

api_secret_key = os.getenv("API_KEY")

sqlalchemy_database_url = os.getenv("SQLALCHEMY_DB_URL")