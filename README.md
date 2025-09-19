# Acacium Cloud Security Assessment & Exploitation Toolkit

This project provides a Python-based toolkit for assessing and exploiting vulnerabilities within cloud environments (AWS, Azure, GCP). It aims to help red teamers identify misconfigurations and leverage cloud-specific attack vectors.

## Features

-   **Cloud Environment Enumeration:** Discover and map cloud resources.
-   **Misconfiguration Identification:** Check for common cloud misconfigurations (e.g., public storage, permissive IAM).
-   **Access Key/Credential Harvesting:** Search for exposed cloud credentials.
-   **Privilege Escalation (Cloud IAM):** Identify and exploit IAM policy misconfigurations.
-   **Lateral Movement (Cloud):** Automate techniques for moving between cloud resources/accounts.

## Getting Started

### Prerequisites

-   Python 3.x
-   Cloud provider SDKs (e.g., `boto3` for AWS, `azure-identity` for Azure, `google-cloud-storage` for GCP).
    *   **Note:** These SDKs require proper configuration (e.g., AWS credentials, Azure service principal, GCP service account) to interact with your cloud environment.

### Setup

1.  **Clone the repository (if standalone) or navigate to the project directory:**

    ```bash
    # If standalone repo
    git clone <repository_url>
    cd Acacium-Cloud-Toolkit

    # If part of a larger project
    cd Acacium-Cloud-Toolkit
    ```

2.  **Install Python dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

3.  **Configure Cloud Credentials:**

    Follow your cloud provider's documentation to configure credentials for programmatic access (e.g., AWS CLI `aws configure`, Azure CLI `az login`, GCP `gcloud auth application-default login`).

4.  **Run the Orchestrator:**

    ```bash
    python src/main_orchestrator.py
    ```

## Usage

The `main_orchestrator.py` script will guide you through the available modules for cloud enumeration, misconfiguration checking, credential harvesting, and exploitation.

## License

This project is licensed under the [MIT License](LICENSE).

## Disclaimer

Please review the [Disclaimer](DISCLAIMER.md) for important information regarding the use of this software.
