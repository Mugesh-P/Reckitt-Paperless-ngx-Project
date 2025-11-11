# paperless/storages_backends.py
from django.conf import settings
from storages.backends.azure_storage import AzureStorage
from azure.storage.blob import BlobServiceClient
from azure.identity import DefaultAzureCredential
import os

class AzureManagedStorage(AzureStorage):
    def __init__(self, *args, **kwargs):
        account_name = os.environ.get("AZURE_ACCOUNT_NAME")
        container = os.environ.get("AZURE_CONTAINER")
        account_key = os.environ.get("AZURE_ACCOUNT_KEY")

        if not account_name or not container:
            raise RuntimeError("AZURE_ACCOUNT_NAME and AZURE_CONTAINER are required")

        account_url = f"https://{account_name}.blob.core.windows.net"

        try:
            credential = DefaultAzureCredential()
            self._blob_service_client = BlobServiceClient(account_url=account_url, credential=credential)
        except Exception:
            if not account_key:
                raise RuntimeError("No valid Azure credentials found.")
            self._blob_service_client = BlobServiceClient(account_url=account_url, credential=account_key)

        kwargs["account_name"] = account_name
        kwargs["azure_container"] = container

        super().__init__(*args, **kwargs)
