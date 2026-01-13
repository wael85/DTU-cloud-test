import os
from collections.abc import Mapping
from typing import Any

from googleapiclient import discovery
from googleapiclient.errors import HttpError
from google.oauth2 import service_account
def list_gcp_projects(service_account: str | Mapping[str, Any]) -> None:
    """List accessible GCP projects for the provided service account.

    Args:
        service_account: Either a path to a service account JSON file, or the parsed JSON
            as a mapping (dict-like).
    """
    try:
        scopes = ["https://www.googleapis.com/auth/cloud-platform"]
        if isinstance(service_account, Mapping):
            credentials = service_account.Credentials.from_service_account_info(service_account, scopes=scopes)
        else:
            credentials = service_account.Credentials.from_service_account_file(service_account, scopes=scopes)

        service = discovery.build("cloudresourcemanager", "v1", credentials=credentials)
        response = service.projects().list().execute()

        projects = response.get("projects", [])
        if not projects:
            print("No projects found.")
            return

        for project in projects:
            print(f"Project ID: {project.get('projectId')}, Name: {project.get('name')}")

    except HttpError as exc:
        print(f"An error occurred: {exc}")
    except Exception as exc:
        print(f"An unexpected error occurred: {exc}")
        
if __name__ == "__main__":
    service_account_file = os.environ.get("GOOGLE_APPLICATION_CREDENTIALS")
    if not service_account_file:
        raise SystemExit(
            "Set GOOGLE_APPLICATION_CREDENTIALS to a service account JSON file path, e.g.\n"
            "  $env:GOOGLE_APPLICATION_CREDENTIALS='C:\\path\\to\\service-account.json'"
        )

    list_gcp_projects(service_account_file)
 
