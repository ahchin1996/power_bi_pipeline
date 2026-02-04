import requests
from requests import HTTPError

class rportOperation:
    def __init__(self, token: str, workspaceID: str):
        self.token = token
        self.workspaceID = workspaceID
    
    # Returns a list of reports from the specified workspace.nm
    def getReportsList(self) -> dict:
        headers = {
            'Authorization': 'Bearer ' + self.token
        }
        response = requests.get(
            # Returns a list of reports from the specified workspace.
            f'https://api.powerbi.com/v1.0/myorg/groups/{self.workspaceID}/reports',
            headers=headers
            )
        response.raise_for_status
        response.content

        if response.status_code in [200,202]:
            data = response.json()
            reportIdDict = {}
            for post in data['value']:
                reportIdDict[post['name']] = post
        else:
            Exception("Function Name: utils.azure_function.getReportsList")
            raise HTTPError(response.status_code, f"HTTP error: {response.status_code} - {response.text}")
        
        return reportIdDict
    
    # Deletes the specified report from the specified workspace.
    def deleteReport(self, reportID:str) -> None:
        headers = {
            'Authorization': 'Bearer ' + self.token
        }

        delete_api_url = f'https://api.powerbi.com/v1.0/myorg/groups/{self.workspaceID}/reports/{reportID}'
        response = requests.delete(delete_api_url, headers=headers)
        
        if response.status_code not in [200,202]:
            Exception("Function Name: utils.azure_function.deleteReport")
            raise HTTPError(response.status_code, f"HTTP error: {response.status_code} - {response.text}")
        else:
            response.raise_for_status
            response.content

            print(f"Report ID {reportID} is deleted successfully!")

    # Deletes the specified dataset from the specified workspace.
    def deleteDataset(self, datasetID:str) -> None:
        headers = {
            'Authorization': 'Bearer ' + self.token
        }

        delete_api_url = f'https://api.powerbi.com/v1.0/myorg/groups/{self.workspaceID}/datasets/{datasetID}'
        response = requests.delete(delete_api_url, headers=headers)
        
        if response.status_code not in [200,202]:
            Exception("Function Name: utils.azure_function.deleteDataset")
            raise HTTPError(response.status_code, f"HTTP error: {response.status_code} - {response.text}")
        else:
            response.raise_for_status
            response.content

            print(f"Dataset ID {datasetID} is deleted successfully!")

    def importReport(self, file_path:str, file_name:str):
        try:
            with open(file_path, "rb") as pbix_file:
                # upload API URL
                upload_url = f"https://api.powerbi.com/v1.0/myorg/groups/{self.workspaceID}/imports"
                headers = {
                    "Authorization": f"Bearer {self.token}",
                    "Content-Type": 'multipart/form-data'
                }
                para = {
                    "datasetDisplayName":file_name,
                    "nameConflict" : "CreateOrOverwrite"
                }

                files = {
                    "file": (file_path.split("/")[-1], pbix_file, "application/octet-stream")
                }

                response = requests.post(upload_url, headers=headers, params=para, files=files)
                if response.status_code not in  [200,202]:
                    Exception("Function Name: utils.azure_function.importReport")
                    raise HTTPError(response.status_code, f"HTTP error: {response.status_code} - {response.text}")
                else:
                    response.raise_for_status
                    response.content

                print(f"file name {file_name} is upload successfully!")
        except FileNotFoundError:
            print(f'{file_path} not found.')