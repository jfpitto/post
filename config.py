import os
from dotenv import load_dotenv
load_dotenv()

INSTAGRAM_USER = os.getenv('IG_USER')
INSTAGRAM_PASS = os.getenv('IG_PASS')

# Opcional, para subir a Cloudinary si lo configuras
CLOUDINARY_CLOUD_NAME = os.getenv('CLOUDINARY_CLOUD_NAME')
CLOUDINARY_API_KEY = os.getenv('CLOUDINARY_API_KEY')
CLOUDINARY_API_SECRET = os.getenv('CLOUDINARY_API_SECRET')
