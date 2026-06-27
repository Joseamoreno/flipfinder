import os
from dotenv import load_dotenv

load_dotenv()

class Config:

    SECRET_KEY=os.getenv("SECRET_KEY")

    DATABASE=os.getenv("DATABASE")

    HOST=os.getenv("HOST")

    PORT=int(os.getenv("PORT"))

    SCAN_INTERVAL=int(os.getenv("SCAN_INTERVAL"))

    EBAY_CLIENT_ID=os.getenv("EBAY_CLIENT_ID")

    EBAY_CLIENT_SECRET=os.getenv("EBAY_CLIENT_SECRET")
