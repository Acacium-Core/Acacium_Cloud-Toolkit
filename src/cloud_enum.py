import subprocess

def run_command(command, check=False, error_message=""):
    """Helper to run shell commands and return output, with optional error checking and custom message."""
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True, check=check)
        if result.returncode != 0:
            if error_message:
                print(f"    Error: {error_message}")
            else:
                print(f"    Command failed: {command}\n    Stderr: {result.stderr.strip()}")
            return None # Return None on failure
        return result.stdout.strip()
    except FileNotFoundError:
        print(f"    Error: Command '{command.split()[0]}' not found. Please ensure it's installed and in your PATH.")
        return None
    except Exception as e:
        print(f"    Unexpected error executing command '{command}': {e}")
        return None

def enumerate_aws_s3_buckets():
    """Enumerates AWS S3 buckets (requires AWS CLI configured)."""
    print("[+] Enumerating AWS S3 bucket enumeration (requires AWS CLI)...")
    # In a real tool, this would use boto3: s3_client.list_buckets()
    output = run_command("aws s3 ls", error_message="AWS CLI command failed. Check installation and configuration.")
    if output:
        if "Unable to locate credentials" in output:
            print("    AWS credentials not configured. Please run 'aws configure'.")
            return None
        elif "An error occurred" in output:
            print(f"    AWS CLI error: {output}")
            return None
        else:
            print("    AWS S3 Buckets Found:")
            print(f"        {output}")
            return output
    else:
        print("    No AWS S3 buckets found or accessible, or AWS CLI not working.")
        return None

def enumerate_azure_storage_accounts():
    """Enumerates Azure Storage Accounts (requires Azure CLI configured)."""
    print("[+] Enumerating Azure Storage Account enumeration (requires Azure CLI)...")
    # In a real tool, this would use azure-sdk: storage_client.storage_accounts.list()
    output = run_command("az storage account list --query '[].name' -o tsv", error_message="Azure CLI command failed. Check installation and configuration.")
    if output:
        if "az login" in output:
            print("    Azure credentials not configured. Please log in with 'az login'.")
            return None
        elif "ERROR" in output:
            print(f"    Azure CLI error: {output}")
            return None
        else:
            print("    Azure Storage Accounts Found:")
            print(f"        {output}")
            return output
    else:
        print("    No Azure Storage Accounts found or accessible, or Azure CLI not working.")
        return None

def enumerate_gcp_buckets():
    """Enumerates GCP Storage Buckets (requires gcloud CLI configured)."""
    print("[+] Enumerating GCP Storage Bucket enumeration (requires gcloud CLI)...")
    # In a real tool, this would use google-cloud-storage: client.list_buckets()
    output = run_command("gsutil ls", error_message="gcloud CLI command failed. Check installation and configuration.")
    if output:
        if "Authentication" in output or "gcloud auth" in output:
            print("    GCP credentials not configured. Please authenticate with 'gcloud auth application-default login'.")
            return None
        elif "ERROR" in output:
            print(f"    GCP CLI error: {output}")
            return None
        else:
            print("    GCP Storage Buckets Found:")
            print(f"        {output}")
            return output
    else:
        print("    No GCP Storage Buckets found or accessible, or gcloud CLI not working.")
        return None

def run(args):
    print("\n--- Running Cloud Environment Enumeration Module ---")
    print(f"Arguments received: {args}")

    results = {}
    results['aws_s3_buckets'] = enumerate_aws_s3_buckets()
    results['azure_storage_accounts'] = enumerate_azure_storage_accounts()
    results['gcp_buckets'] = enumerate_gcp_buckets()

    print("--- Cloud Environment Enumeration Module Finished ---")
    return results

if __name__ == "__main__":
    run([])