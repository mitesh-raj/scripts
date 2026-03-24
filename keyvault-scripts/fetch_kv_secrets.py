"""Fetch all secrets (names and values) from Azure Key Vault.

Prerequisites:
    pip install azure-identity azure-keyvault-secrets

Authentication options (recommended):
- AZURE_CLIENT_ID + AZURE_TENANT_ID + AZURE_CLIENT_SECRET
- or MSI/managed identity (if running in Azure environment)
- or Azure CLI logged in account
"""

import os
from azure.identity import DefaultAzureCredential
from azure.keyvault.secrets import SecretClient


def fetch_key_vault_secrets(vault_url: str):
    credential = DefaultAzureCredential()
    client = SecretClient(vault_url=vault_url, credential=credential)

    secrets = []
    for secret_props in client.list_properties_of_secrets():
        name = secret_props.name
        # get latest version value
        secret = client.get_secret(name)
        secrets.append((name, secret.value))
    return secrets


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Fetch all secrets from Azure Key Vault")
    vault_source_group = parser.add_mutually_exclusive_group(required=True)
    vault_source_group.add_argument(
        "--vault-name",
        help="Key Vault name (e.g. myvault)",
    )
    vault_source_group.add_argument(
        "--vault-url",
        help="Full Key Vault URL",
    )
    args = parser.parse_args()

    if args.vault_url:
        vault_url = args.vault_url
        vault_name = args.vault_url.split("//")[-1].split(".")[0]
    else:
        vault_name = args.vault_name
        vault_url = f"https://{vault_name}.vault.azure.net/"

    output_file = f"{vault_name}.kv"
    print(f"Using Key Vault URL: {vault_url}")
    print(f"Output file: {output_file}")

    secrets = fetch_key_vault_secrets(vault_url)

    if not secrets:
        print("No secrets found.")
    else:
        with open(output_file, "w", encoding="utf-8") as kvfile:
            for name, value in secrets:
                sanitized_value = "" if value is None else str(value).replace("\n", "\\n")
                kvfile.write(f"{name} = {sanitized_value}\n")

        print(f"Saved {len(secrets)} secrets to {output_file}")
