import os

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY") or "aiclassflow_secret_key"