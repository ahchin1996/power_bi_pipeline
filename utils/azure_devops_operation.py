import requests
from requests import HTTPError

class pipelineOperation:
    def __init__(self, token:str, organization:str, project:str):
        self.token = token
        self.project = project
        self.organization = organization
        
    def getGroupId(self):
        headers = {
            'Authorization': "Bearer " + self.token,
            "Content-Type": "application/json"
        }
        response = requests.get(
            f"https://dev.azure.com/{self.organization}/{self.project}/_apis/distributedtask/variablegroups?api-version=5.0-preview.1",
            headers=headers
        )
        response.raise_for_status
        response.content
        
        if response.status_code in [200]:
            data = response.json()

            group_id = '-1'
            for row in data['value']:
                key_lists = list(row['variables'].keys())
                if row['name'] == "release_tag":
                    group_id = row['id']
                    print(group_id)

            if group_id == '-1':
                raise SystemExit("There is no group_id in variable group list.")
            
            print(f"Finding Group ID: {group_id} successfully!")
        else:
            Exception("Function Name: utils.pipelineOperation.getGroupId Failed!")
            raise HTTPError(response.status_code, f"HTTP error: {response.status_code} - {response.text}")
        
        return group_id
    
    def updateLatestTag(self, group_id:str, new_value:str):
        headers = {
            'Authorization': "Bearer " + self.token,
            "Content-Type": "application/json"
        }
        response = requests.put(
            # Get a list of releases
            f"https://dev.azure.com/{self.organization}/{self.project}/_apis/distributedtask/variablegroups/{group_id}?api-version=5.1-preview.1",
            headers=headers,
            json={
                    "variables": {
                        "tag": {
                        "value": new_value
                        
                        }
                    },
                    "type": "Vsts",
                    "name": "release_tag",
                    "description": "Updated variable group"
            }
        )
        if response.status_code in [200]:
            print(f"Latest TAG: {new_value} updates successfully!")
        else:
            Exception("Function Name: utils.pipelineOperation.updateLatestTag Failed!")
            raise HTTPError(response.status_code, f"HTTP error: {response.status_code} - {response.text}")