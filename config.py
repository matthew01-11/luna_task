from dotenv import load_dotenv
import os

load_dotenv(override=True)


class Config:
    BASE_URL = os.getenv("BASE_URL")
    TOKEN = os.getenv("TOKEN")
    WALLET = os.getenv("WALLET")
    MAX_WAIT = os.getenv("MAX_WAIT")
    POLL_INTERVAL = os.getenv("POLL_INTERVAL")