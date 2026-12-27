import requests

username = "octocat"
page = 1
all_repos = []

while True:
    r = requests.get(f"https://api.github.com/users/{username}/repos?page={page}&per_page=100")
    repos = r.json()

    if not repos:
        break

    all_repos.extend(repos)
    page += 1

print(f"Всего репозиториев: {len(all_repos)}")

for repo in all_repos[:3]:
    print(f"{repo['name']} — звёзд: {repo['stargazers_count']}")
