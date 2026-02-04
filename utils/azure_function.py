import msal
import json
import os

def get_access_token():
    
    client = msal.ConfidentialClientApplication(
        client_id= os.environ.get("AZURE_CLIENT_ID"),
        client_credential= os.environ.get("AZURE_CLIENT_SECRET"),
        authority= os.environ.get("AUTHORITY_URL") + os.environ.get("AZURE_TENANT_ID")
    )
    result = client.acquire_token_for_client(scopes=[os.environ.get("SCOPES")])

    if not "access_token" in result:
        print(result.get("error"))
        print(result.get("error_description"))
        print(result.get("correlation_id"))
        raise Exception("Failed to get access token")

    return result['access_token']