import os
import re

def search_for_cloud_credentials_in_files(search_paths):
    """Searches for common cloud credential patterns in specified files/directories."""
    print("[+] Searching for cloud credentials in files...")
    credential_patterns = {
        "AWS_ACCESS_KEY_ID": r"AKIA[0-9A-Z]{16}",
        "AWS_SECRET_ACCESS_KEY": r"[0-9a-zA-Z/+]{40}",
        "AZURE_CLIENT_SECRET": r"[\w-]{32,128}", # Simplified, actual secrets vary
        "GCP_PRIVATE_KEY_ID": r"private_key_id\": \"[a-f0-9]{40}\"",
        "GCP_PRIVATE_KEY": r"-----BEGIN PRIVATE KEY-----[\\s\\S]*-----END PRIVATE KEY-----"
    }
    found_creds = {}

    for path in search_paths:
        if os.path.isdir(path):
            for root, _, files in os.walk(path):
                for file_name in files:
                    file_path = os.path.join(root, file_name)
                    try:
                        with open(file_path, 'r', errors='ignore') as f:
                            content = f.read()
                            for cred_type, pattern in credential_patterns.items():
                                matches = re.findall(pattern, content)
                                if matches:
                                    if file_path not in found_creds:
                                        found_creds[file_path] = {}
                                    found_creds[file_path][cred_type] = matches
                                    print(f"    Found {cred_type} in {file_path}")
                    except Exception as e:
                        # print(f"    Error reading {file_path}: {e}")
                        pass # Ignore unreadable files
        elif os.path.isfile(path):
            try:
                with open(path, 'r', errors='ignore') as f:
                    content = f.read()
                    for cred_type, pattern in credential_patterns.items():
                        matches = re.findall(pattern, content)
                        if matches:
                            if path not in found_creds:
                                found_creds[path] = {}
                            found_creds[path][cred_type] = matches
                            print(f"    Found {cred_type} in {path}")
            except Exception as e:
                # print(f"    Error reading {path}: {e}")
                pass # Ignore unreadable files

    if not found_creds:
        print("    No cloud credentials found in specified paths.")
    return found_creds

def run(args):
    print("\n--- Running Credential Harvester Module ---")
    print(f"Arguments received: {args}")

    if not args:
        print("Usage: python main_orchestrator.py cred_harvester --args <path_to_search1> [path_to_search2]...")
        print("Example: python main_orchestrator.py cred_harvester --args . /var/www/html")
        return

    search_paths = args
    results = {}
    results['found_credentials'] = search_for_cloud_credentials_in_files(search_paths)

    print("\n    (For comprehensive credential harvesting, consider integrating with tools like Trufflehog,")
    print("    or specialized cloud credential scanners, and ensure proper permissions.)")

    print("--- Credential Harvester Module Finished ---")
    return results

if __name__ == "__main__":
    # Example usage:
    # Create dummy files for testing:
    # echo "AWS_ACCESS_KEY_ID=AKIAIOSFODNN7EXAMPLE" > test_aws_creds.txt
    # echo "private_key_id\": \"abcdef0123456789abcdef0123456789abcdef01\"" > test_gcp_key.json
    # run(["."]) # Search current directory
    run(["."])