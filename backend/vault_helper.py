
import os
import requests

def get_vault_secret(secret_path):
    vault_addr = os.getenv('VAULT_ADDR', 'http://vault:8200') # أو http://localhost:8200 حسب مكان التشغيل
    vault_token = os.getenv('VAULT_TOKEN', 'myroottoken')
    
    url = f"{vault_addr}/v1/secret/data/{secret_path}"
    headers = {"X-Vault-Token": vault_token}
    
    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            data = response.json()
            # الأسرار تكون مخزنة داخل مفتاح data -> data
            return data.get('data', {}).get('data', {})
        else:
            print(f"Error fetching secret: {response.status_code}")
            return {}
    except Exception as e:
        print(f"Connection error to Vault: {e}")
        return {}

# مثال على الاستخدام:
secrets = get_vault_secret('myapp')
db_password = secrets.get('db_password')
api_key = secrets.get('api_key')

print("Loaded Password:", db_password)
