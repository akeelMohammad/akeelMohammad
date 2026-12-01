
import json
import subprocess
from pathlib import Path
from collections import Counter
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parent.parent

config = json.loads(
    (ROOT / "config.json").read_text(encoding="utf-8")
)

username = config["username"]

QUERY = """
query($login: String!, $cursor: String) {
  user(login: $login) {
    login
    name
    followers {
      totalCount
    }
    repositories(
      first: 100
      after: $cursor
      ownerAffiliations: OWNER
      privacy: PUBLIC
    ) {
      totalCount
      pageInfo {
        hasNextPage
        endCursor
      }
      nodes {
        name
        isFork
        isArchived
        stargazerCount
        primaryLanguage {
          name
          color
        }
      }
    }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            date
            weekday
            contributionCount
            color
          }
        }
      }
    }
  }
}
"""


def fetch_page(cursor=None):
    command = [
        "gh", "api", "graphql",
        "-f", f"query={QUERY}",
        "-f", f"login={username}"
    ]

    if cursor:
        command.extend(["-f", f"cursor={cursor}"])

    result = subprocess.run(
        command,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True
    )

    response = json.loads(result.stdout)

    if response.get("errors"):
        raise RuntimeError(response["errors"])

    return response["data"]["user"]


def fetch_stats():
    print(f"Fetching GitHub statistics for {username}...")

    user = fetch_page()
    repositories = user["repositories"]["nodes"].copy()
    page_info = user["repositories"]["pageInfo"]

    while page_info["hasNextPage"]:
        page = fetch_page(page_info["endCursor"])
        repositories.extend(page["repositories"]["nodes"])
        page_info = page["repositories"]["pageInfo"]

    contributions = user["contributionsCollection"]
    calendar = contributions["contributionCalendar"]

    days = [
        day
        for week in calendar["weeks"]
        for day in week["contributionDays"]
    ]

    days.sort(key=lambda day: day["date"])

    longest_streak = 0
    current_streak = 0

    for day in days:
        if day["contributionCount"] > 0:
            current_streak += 1
            longest_streak = max(
                longest_streak,
                current_streak
            )
        else:
            current_streak = 0

    # Today is allowed to be empty while still in progress.
    if days:
        today = datetime.now(timezone.utc).date().isoformat()

        if days[-1]["date"] == today:
            if days[-1]["contributionCount"] == 0:
                current_streak = 0

                for day in reversed(days[:-1]):
                    if day["contributionCount"] == 0:
                        break
                    current_streak += 1

    languages = Counter()
    language_colors = {}

    for repo in repositories:
        language = repo["primaryLanguage"]

        if language and not repo["isFork"]:
            name = language["name"]
            languages[name] += 1
            language_colors[name] = language["color"]

    total_language_repos = sum(languages.values())

    language_stats = [
        {
            "name": name,
            "repositories": count,
            "percentage": round(
                count / total_language_repos * 100, 1
            ),
            "color": language_colors[name]
        }
        for name, count in languages.most_common()
    ]

    stats = {
        "username": username,
        "display_name": config["display_name"],
        "repositories": len(repositories),
        "followers": user["followers"]["totalCount"],
        "stars": sum(
            repo["stargazerCount"]
            for repo in repositories
        ),
        "forks": sum(
            repo["isFork"] for repo in repositories
        ),
        "commits": contributions["totalCommitContributions"],
        "pull_requests": contributions[
            "totalPullRequestContributions"
        ],
        "issues": contributions["totalIssueContributions"],
        "total_contributions": calendar["totalContributions"],
        "current_streak": current_streak,
        "longest_streak": longest_streak,
        "ongoing_projects": config["ongoing_projects"],
        "languages": language_stats,
        "contribution_calendar": calendar["weeks"],
        "last_updated": datetime.now(timezone.utc).isoformat()
    }

    return stats


def main():
    stats = fetch_stats()

    assets = ROOT / "assets"
    assets.mkdir(exist_ok=True)

    output = assets / "stats.json"

    output.write_text(
        json.dumps(stats, indent=2),
        encoding="utf-8"
    )

    print("\nGitHub statistics fetched successfully!\n")

    for key in [
        "repositories",
        "followers",
        "stars",
        "forks",
        "commits",
        "total_contributions",
        "current_streak",
        "longest_streak"
    ]:
        print(f"{key.replace('_', ' ').title()}: {stats[key]}")

    print(f"\nStatistics saved to {output}")


if __name__ == "__main__":
    main()
