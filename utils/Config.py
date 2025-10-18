import os
from dotenv import load_dotenv
load_dotenv()


class Config:
    CONTAINER_NAME = os.getenv("CONTAINER_NAME")
    STORAGE_CONECTION_STRING = os.getenv("STORAGE_CONECTION_STRING")
    ACCOUNT_NAME = os.getenv("ACCOUNT_NAME")
    DOC_KEY = os.getenv("DOC_KEY")
    DOC_ENDPOINT = os.getenv("DOC_ENDPOINT")