import os 
import sys
script_dir = os.path.dirname(os.path.abspath(sys.argv[0]))
os.chdir(script_dir)

from utils.detect_changes import find_new_or_change_file
from utils.azure_function import get_access_token
from utils.power__bi_operation import rportOperation

from dotenv import load_dotenv
load_dotenv(f'instance/{os.getenv("INSTANCE")}.env')
print("execution environment: " + os.getenv("INSTANCE"))
print('workspace: ' + os.getenv('WORKSPACE'))

def main():
    # finding files are new or change
    file_list = find_new_or_change_file('.')

    # The file name which is pbix will be collect.
    publish_report_list = []
    for file_name in file_list:
        if ".pbix" in file_name:
            publish_report_list = publish_report_list + [file_name]

    if not publish_report_list:
        print("No reports need to update.")
        print("There is no changes in this session.")
        raise sys.exit(0)

    # get power bi api token
    token = get_access_token()
    
    # get deploy environment workspace id
    workspace_id = os.getenv('WORKSPACE')
    print(workspace_id)

    # Definition of power bi operation class
    powerBiOperation = rportOperation(token=token, workspaceID=workspace_id)

    #  the report list in this workspace id
    reportList = powerBiOperation.getReportsList()

    # delete old dataset of report 
    # if you remove datset, the rport will remove too.
    # for report in publish_report_list:
    #     file_name, file_extension = os.path.splitext(os.path.basename(report))
    #     if file_name in reportList:
    #         reportid = reportList[file_name]['datasetId']
    #         print(reportid)
    #         powerBiOperation.deleteDataset(reportid)

    for report in publish_report_list:
        file_name, file_extension = os.path.splitext(os.path.basename(report))
        absolute_path = os.path.abspath(report)
        print(absolute_path)
        powerBiOperation.importReport(file_path=absolute_path, file_name=file_name)

if __name__ == "__main__":
    main()