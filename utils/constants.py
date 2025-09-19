import os
from dotenv import load_dotenv

# loading env variables
load_dotenv()


# env variables
AWS_ACCESS_KEY = os.getenv("AWS_ACCESS_KEY")
AWS_SECRET_KEY = os.getenv("AWS_SECRET_KEY")
AWS_DEFAULT_REGION = os.getenv("AWS_DEFAULT_REGION")


# constants
EXTERNAL_S3_DATA_BUCKET = "project-partials-1745563858222"
CFT_STACK_NAME = "s3-static-website-hoisting"
CFT_FILE_NAME = CFT_STACK_NAME + ".yml"
CFT_STACK_TEMPLATE_URL = f"https://{EXTERNAL_S3_DATA_BUCKET}.s3.{AWS_DEFAULT_REGION}.amazonaws.com/{CFT_FILE_NAME}"
