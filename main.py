import requests
import pandas as pd
import matplotlib.pyplot as plt

def main():
    url = "https://api.github.com/search/repositories"
    url_addons = {
        "q": "created:>2024-01-01",
        "sort": "stars", #Githib only returns 100 repos at a time, so sorting by stars ensures we get the 100 most popular
        "order": "desc",
        "per_page": 100
    }

    #Not verifying SSL due to company firewalls
    response = requests.get(url, params=url_addons, verify=False)
    data = response.json()

    repos = data["items"]

    print("Number of repos returned:", len(repos))
    
    language_stars = {}
    
    for repo in repos:
        language = repo["language"]
        stars = repo["stargazers_count"]

        if language is None:
            continue
    
        if language not in language_stars:
            language_stars[language] = 0

        language_stars[language] += stars



    df = pd.DataFrame(
        list(language_stars.items()),
        columns=["Language", "Total Stars"]
    )

    df = df.sort_values("Total Stars", ascending=False)

    # ✅ plot
    df.plot.bar(x="Language", y="Total Stars", legend=False)
    plt.title("Popular Programming Languages by GitHub Stars")
    plt.tight_layout()
    plt.show()

main()
