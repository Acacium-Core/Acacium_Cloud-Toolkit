import subprocess
import re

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

def check_public_s3_buckets():
    """Checks for publicly accessible AWS S3 buckets (requires AWS CLI configured)."""
    print("[+] Checking for publicly accessible AWS S3 buckets (requires AWS CLI)...")
    # This is a simplified check. A real check would iterate through all buckets and check their ACLs/policies.
    # Example: aws s3api get-bucket-policy --bucket <bucket-name>
    # Example: aws s3api get-bucket-acl --bucket <bucket-name>
    output = run_command("aws s3 ls s3:// 2>&1", error_message="AWS CLI command failed. Check installation and configuration.")
    if output:
        if "Unable to locate credentials" in output:
            print("    AWS credentials not configured. Please run 'aws configure'.")
            return None
        elif "An error occurred" in output:
            print(f"    AWS CLI error: {output}")
            return None
        else:
            print("    AWS S3 Buckets listed. Manual verification needed for public access:")
            print(f"        {output}")
            print("    (To check public access, use 'aws s3api get-bucket-policy --bucket <bucket-name>' and 'aws s3api get-bucket-acl --bucket <bucket-name>')")
            return output
    else:
        print("    No AWS S3 buckets found or accessible, or AWS CLI not working.")
        return None

def check_overly_permissive_iam_policies():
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

def run(args):
    print("\n--- Running Misconfiguration Checker Module ---")
    print(f"Arguments received: {args}")

    results = {}
    results['public_s3_buckets'] = check_public_s3_buckets()
    results['overly_permissive_iam_policies'] = check_overly_permissive_iam_policies()

    print("\n    (For comprehensive misconfiguration checks, integrate with cloud security posture management (CSPM) tools or")
    print("    leverage cloud provider SDKs to analyze configurations in detail.)")

    print("--- Misconfiguration Checker Module Finished ---")
    return results

if __name__ == "__main__":
    run([])