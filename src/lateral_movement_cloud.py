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
        return f"Error executing command '{command}': {e}"

def simulate_aws_cross_account_access():
    """Simulates attempting cross-account access in AWS (requires AWS CLI configured)."""
    print("[+] Simulating AWS cross-account access attempt...")
    # In a real tool, this would involve assuming a role in another account
    # Example: aws sts assume-role --role-arn arn:aws:iam::OTHER_ACCOUNT_ID:role/CrossAccountRole --role-session-name CrossAccountSession
    output = run_command("aws sts get-caller-identity 2>&1", error_message="AWS CLI command failed. Check installation and configuration.")
    if output:
        if "Unable to locate credentials" in output:
            print("    AWS credentials not configured. Please run 'aws configure'.")
            return None
        elif "An error occurred" in output:
            print(f"    AWS CLI error: {output}")
            return None
        else:
            print("    Simulated: Attempting to assume role in another account. Current identity:")
            print(f"        {output}")
            print("    (To perform actual cross-account access, you would use 'aws sts assume-role' with appropriate role ARNs.)")
            return output
    else:
        print("    AWS CLI not working or no identity found.")
        return None

def simulate_azure_lateral_movement():
    """Simulates Azure lateral movement (e.g., accessing resources in another subscription)."""
    print("[+] Simulating Azure lateral movement attempt...")
    # In a real tool, this would involve using compromised credentials to access other resources
    # Example: az account show --query 'id' -o tsv (to show current subscription)
    output = run_command("az account show --query 'name' -o tsv 2>&1", error_message="Azure CLI command failed. Check installation and configuration.")
    if output:
        if "az login" in output:
            print("    Azure credentials not configured. Please log in with 'az login'.")
            return None
        elif "ERROR" in output:
            print(f"    Azure CLI error: {output}")
            return None
        else:
            print("    Simulated: Attempting to access resources in another subscription. Current subscription:")
            print(f"        {output}")
            print("    (To perform actual lateral movement, you would use 'az' commands with compromised credentials or misconfigurations.)")
            return output
    else:
        print("    Azure CLI not working or no subscription found.")
        return None

def run(args):
    print("\n--- Running Lateral Movement (Cloud) Module ---\n")
    print(f"Arguments received: {args}")

    results = {}
    results['aws_cross_account_access'] = simulate_aws_cross_account_access()
    results['azure_lateral_movement'] = simulate_azure_lateral_movement()

    print("\n    (For comprehensive cloud lateral movement, integrate with specialized tools and")
    print("    leverage compromised credentials or misconfigurations to pivot between resources.)")

    print("--- Lateral Movement (Cloud) Module Finished ---")
    return results

if __name__ == "__main__":
    run([])