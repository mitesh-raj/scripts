# Azure Key Vault Secrets Fetcher

A simple Python script to fetch all secrets (names and values) from an Azure Key Vault and save them to a file in `key = value` format.

## Prerequisites

- Python 3.7 or later
- Azure subscription with a Key Vault
- Appropriate permissions to read secrets from the Key Vault

## Installation

1. **Clone or navigate to the project directory:**
   ```bash
   cd /path/to/scripts
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment:**
   - On Windows (PowerShell):
     ```powershell
     .\venv\Scripts\Activate.ps1
     ```
   - On Windows (Command Prompt):
     ```cmd
     .\venv\Scripts\activate.bat
     ```
   - On Linux/macOS:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Authentication Setup

The script uses Azure's `DefaultAzureCredential`, which attempts authentication in the following order:

1. **Environment variables** (recommended for scripts/CI):
   - Set `AZURE_TENANT_ID`
   - Set `AZURE_CLIENT_ID`
   - Set `AZURE_CLIENT_SECRET`

   Example (Linux/macOS):
   ```bash
   export AZURE_TENANT_ID="your-tenant-id"
   export AZURE_CLIENT_ID="your-client-id"
   export AZURE_CLIENT_SECRET="your-client-secret"
   ```

   Example (Windows PowerShell):
   ```powershell
   $env:AZURE_TENANT_ID = "your-tenant-id"
   $env:AZURE_CLIENT_ID = "your-client-id"
   $env:AZURE_CLIENT_SECRET = "your-client-secret"
   ```

2. **Managed Identity** (if running in Azure environment, e.g., VM, App Service)

3. **Azure CLI** (if logged in):
   ```bash
   az login --scope https://vault.azure.net/.default
   ```

4. **Visual Studio Code** (with Azure Resources extension and azure-identity-broker package)

Ensure your Azure account or service principal has the necessary permissions to read secrets from the Key Vault. This typically requires the "Key Vault Secrets User" role or equivalent access policies.

## Usage

Run the script with the Key Vault name:

```bash
python fetch_keyvault_secrets.py --vault-name your-vault-name
```

Or specify the full URL:

```bash
python fetch_keyvault_secrets.py --vault-url https://your-vault-name.vault.azure.net/
```

## Output

- The script creates a file named `{vault-name}.kv` in the current directory.
- Each line is in the format: `secret_name = secret_value`
- Newlines in secret values are escaped as `\n`.
- If a secret value is `None`, it is written as an empty string.

Example output file (`your-vault-name.kv`):
```
secret1 = value1
secret2 = value2 with\nnewline
secret3 = 
```

## Security Notes

- Secret values are sensitive; handle the output file securely.
- Avoid committing the `.kv` file to version control.
- Use environment variables for authentication in production to avoid hardcoding credentials.
- Regularly rotate secrets and update access policies.

## Troubleshooting

- **Authentication errors**: Ensure you are logged in with `az login` or have environment variables set.
- **Permission denied**: Check that your account has read access to the Key Vault secrets.
- **No secrets found**: Verify the vault name/URL and that secrets exist.

## License

This project is provided as-is for educational and operational use.