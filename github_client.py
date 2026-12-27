import requests

class GitHubClient:
    def __init__(self, username):
        self.username = username
        self.base_url = f"https://api.github.com/users/{username}"

    def get_repos(self):
        page = 1
        all_repos = []
        while True:
            r = requests.get(f"{self.base_url}/repos?page={page}&per_page=100")
            repos = r.json()
            if not repos:
                break
            all_repos.extend(repos)
            page += 1
        return all_repos

    def get_profile(self):
        r = requests.get(self.base_url)
        return r.json()

    def get_stars(self):
        repos = self.get_repos()
        return sum(repo["stargazers_count"] for repo in repos)

client = GitHubClient("octocat")
print(client.get_profile()["login"])
print(f"Репозиториев: {len(client.get_repos())}")
print(f"Всего звёзд: {client.get_stars()}")
