import git


def find_new_or_change_file(repo_location):
    # Open specified file 
    repo = git.Repo(repo_location)

    # Check changes
    changes = repo.git.diff("HEAD^", name_only=True).splitlines()

    # return file list
    return changes