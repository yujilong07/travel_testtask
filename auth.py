import secrets
import os
from fastapi import HTTPException, Security
from fastapi.security import HTTPBasic, HTTPBasicCredentials

security = HTTPBasic()

USERNAME = os.getenv("AUTH_USERNAME", "admin")
PASSWORD = os.getenv("AUTH_PASSWORD", "secret")


def authenticate(credentials: HTTPBasicCredentials = Security(security)):
    valid_user = secrets.compare_digest(credentials.username, USERNAME)
    valid_pass = secrets.compare_digest(credentials.password, PASSWORD)
    if not (valid_user and valid_pass):
        raise HTTPException(status_code=401, detail="Unauthorized")
