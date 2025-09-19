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

def check_aws_iam_policy_misconfigurations():
    """Checks for overly permissive AWS IAM policies (requires AWS CLI configured)."""
    print("[+] Checking for overly permissive AWS IAM policies (requires AWS CLI)...")
    # This is a simplified check. A real check would analyze policy documents for "Effect": "Allow" on "Resource": "*" and "Action": "*"
    output = run_command("aws iam list-policies --scope Local --query 'Policies[?contains(PolicyName, `Admin`)].PolicyName' --output text 2>&1", error_message="AWS CLI command failed. Check installation and configuration.")
    if output:
        if "Unable to locate credentials" in output:
            print("    AWS credentials not configured. Please run 'aws configure'.")
            return None
        elif "An error occurred" in output:
            print(f"    AWS CLI error: {output}")
            return None
        else:
            print("    Found policies with 'Admin' in name. Review their permissions for over-permissiveness:")
            print(f"        {output}")
            print("    (Manual review of policy documents is required to confirm over-permissiveness.)")
            return output
    else:
        print("    No obvious overly permissive IAM policies found or AWS CLI not working.")
        return None

def check_azure_rbac_misconfigurations():
    """Checks for overly permissive Azure RBAC roles (requires Azure CLI configured)."""
    print("[+] Checking for overly permissive Azure RBAC roles (requires Azure CLI)...")
    # In a real tool, this would use azure-sdk to list and analyze RBAC assignments
    output = run_command("az role assignment list --query '[?contains(roleDefinitionName, `Owner`)].principalName' -o tsv 2>&1", error_message="Azure CLI command failed. Check installation and configuration.")
    if output:
        if "az login" in output:
            print("    Azure credentials not configured. Please log in with 'az login'.")
            return None
        elif "ERROR" in output:
            print(f"    Azure CLI error: {output}")
            return None
        else:
            print("    Found roles with 'Owner' in name. Review their permissions for over-permissiveness:")
            print(f"        {output}")
            print("    (Manual review of role assignments is required to confirm over-permissiveness.)")
            return output
    else:
        print("    No obvious overly permissive RBAC roles found or Azure CLI not working.")
        return None

def run(args):
    print("\n--- Running Privilege Escalation (IAM) Module ---\n")
    print(f"Arguments received: {args}")

    results = {}
    results['aws_iam_misconfigs'] = check_aws_iam_policy_misconfigurations()
    results['azure_rbac_misconfigs'] = check_azure_rbac_misconfigurations()

    print("\n    (For comprehensive IAM privilege escalation, integrate with specialized tools like Pacu (AWS),")
    print("    or leverage cloud provider SDKs for detailed policy analysis.)")

    print("--- Privilege Escalation (IAM) Module Finished ---")
    return results

if __name__ == "__main__":
    run([])