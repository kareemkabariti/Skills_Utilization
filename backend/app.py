import os
import time
import requests
from flask import Flask

def get_vault_secret(secret_path, retries=10, delay=3):
    vault_addr = os.getenv('VAULT_ADDR', 'http://vault:8200')
    vault_token = os.getenv('VAULT_TOKEN', 'myroottoken')
    
    url = f"{vault_addr}/v1/secret/data/{secret_path}"
    headers = {"X-Vault-Token": vault_token}
    
    for attempt in range(retries):
        try:
            response = requests.get(url, headers=headers, timeout=3)
            if response.status_code == 200:
                data = response.json()
                return data.get('data', {}).get('data', {})
            else:
                print(f"Vault returned status code {response.status_code}, retrying...")
        except Exception as e:
            print(f"Waiting for Vault to be ready (attempt {attempt+1}/{retries}): {e}")
        
        time.sleep(delay)
    
    return {}

print("--> Connecting to Vault to fetch secrets...")
vault_secrets = get_vault_secret('myapp')
DB_PASSWORD = vault_secrets.get('db_password')
API_KEY = vault_secrets.get('api_key')

if DB_PASSWORD:
    print("--> Successfully loaded secrets from Vault!")
    print(f"--> DB Password: {DB_PASSWORD}")
else:
    print("--> Warning: Could not load secrets from Vault (Values are None/Empty).")

TEMPLATE_DIR = os.path.abspath('/frontend/templates')
STATIC_DIR = os.path.abspath('/frontend/static')

app = Flask(__name__, template_folder=TEMPLATE_DIR, static_folder=STATIC_DIR)

from app.routes_frontend import frontend_bp
from app.routes_auth import auth_bp
from app.routes_courses import courses_bp

app.register_blueprint(frontend_bp)
app.register_blueprint(auth_bp)
app.register_blueprint(courses_bp)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)  # nosec B104 B201
