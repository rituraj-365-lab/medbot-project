import os
from dotenv import load_dotenv

load_dotenv()

# Flask
FLASK_PORT = int(os.getenv("FLASK_PORT", 5000))

# Cloudant
CLOUDANT_URL = os.getenv("CLOUDANT_URL")
CLOUDANT_APIKEY = os.getenv("CLOUDANT_APIKEY")
CLOUDANT_DB = os.getenv("CLOUDANT_DB")