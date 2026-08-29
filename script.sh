#!/bin/bash

# Variables
VAULT_ADDR='http://127.0.0.1:8200'
VAULT_TOKEN='myroottoken'
SECRET_PATH='secret/app'
ENV_FILE='./vault_secrets/secrets.env'

# Retrieve secrets from Vault
echo "Retrieving secrets from Vault..."
SECRETS=$(docker exec -e VAULT_ADDR="$VAULT_ADDR" -e VAULT_TOKEN="$VAULT_TOKEN" vault vault kv get -format=json $SECRET_PATH)

if [ $? -ne 0 ]; then
  echo "Failed to retrieve secrets from Vault."
  exit 1
fi

# Extract data and save to .env file
echo "Saving secrets to $ENV_FILE..."
# التأكد من إنشاء المجلد إن لم يكن موجوداً
mkdir -p ./vault_secrets
echo "$SECRETS" | jq -r '.data.data | to_entries[] | .key + "=" + .value' > $ENV_FILE

if [ $? -ne 0 ]; then
  echo "Failed to save secrets to $ENV_FILE."
  exit 1
fi

echo "Secrets successfully pulled and saved to $ENV_FILE!"
