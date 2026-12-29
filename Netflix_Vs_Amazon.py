from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


data_dir = Path(__file__).resolve().parent
primeDf = pd.read_csv(data_dir / "Prime.csv")
netflixDf = pd.read_csv(data_dir / "Netflix.csv")


movies = [netflixDf[netflixDf["type"] == "Movie"], primeDf[primeDf["type"] == "Movie"]]
tvShows = [netflixDf[netflixDf["type"] == "TV Show"], primeDf[primeDf["type"] == "TV Show"]]

print("*" * 43, "Welcome to Netflix Vs Amazon Prime Content Analysis", "*" * 43)
print("For Following Analysis Enter Code:" )
print(
    "Code: Operations\n",
    "1. Show Content Distribution\n",
    "2. Show Content Details\n",
    "3. Show Rating Distribution\n",
    "4. Show Yearly Release Trends\n"
)

choice = input("Enter Code: ").strip()

if choice == "1":
   
    fig, axs = plt.subplots(1, 2, figsize=(12, 6))
    axs[0].pie([len(movies[0]), len(tvShows[0])], labels=["Movies", "TV Shows"], autopct="%1.1f%%")
    axs[1].pie([len(movies[1]), len(tvShows[1])], labels=["Movies", "TV Shows"], autopct="%1.1f%%")
    axs[0].set_title("Netflix Content Distribution")
    axs[1].set_title("Amazon Prime Content Distribution")
    plt.suptitle("Content Distribution: Netflix vs Amazon Prime")
    plt.tight_layout()
    plt.show()

elif choice == "2":
    print("\n--- Netflix Content Details ---")
    print(f"Total Titles: {len(netflixDf)}")
    print(f"Movies: {len(movies[0])}")
    print(f"TV Shows: {len(tvShows[0])}")
    print("\n--- Amazon Prime Content Details ---")
    print(f"Total Titles: {len(primeDf)}")
    print(f"Movies: {len(movies[1])}")
    print(f"TV Shows: {len(tvShows[1])}")

elif choice == "3":
    # Compare identical rating labels across both catalog snapshots.
    # Explicitly count missing ratings rather than dropping them silently.
    netflix_ratings = netflixDf["rating"].astype("string").str.strip().replace("", pd.NA).fillna("Missing rating")
    prime_ratings = primeDf["rating"].astype("string").str.strip().replace("", pd.NA).fillna("Missing rating")
    rating_counts = pd.concat([
        netflix_ratings.value_counts().rename("Netflix"),
        prime_ratings.value_counts().rename("Amazon Prime"),
    ], axis=1).fillna(0).astype(int)
    if rating_counts.empty:
        print("No rating records in either catalog.")
    else:
        # Use one shared top ten, ranked by the combined number of titles.
        rating_counts["Combined"] = rating_counts.sum(axis=1)
        top_ratings = (rating_counts.sort_index()
                       .sort_values("Combined", ascending=False, kind="stable")
                       .head(10)[["Netflix", "Amazon Prime"]])
        ax = top_ratings.plot(kind="bar", figsize=(13, 6), color=["red", "blue"])
        ax.set_title("Top rating labels across both catalog snapshots")
        ax.set_xlabel("Rating label (as recorded)")
        ax.set_ylabel("Number of catalog titles")
        plt.xticks(rotation=45, ha="right")
        plt.tight_layout()
        plt.show()

elif choice == "4":
    netflix_years = pd.to_numeric(netflixDf["release_year"], errors="coerce").dropna()
    prime_years = pd.to_numeric(primeDf["release_year"], errors="coerce").dropna()
    all_years = pd.concat([netflix_years, prime_years])
    if all_years.empty:
        print("No valid release years in either catalog.")
    else:
        latest_year = int(all_years.max())
        years = range(latest_year - 19, latest_year + 1)
        netflix_counts = netflix_years.value_counts().reindex(years, fill_value=0)
        prime_counts = prime_years.value_counts().reindex(years, fill_value=0)
        fig, ax = plt.subplots(figsize=(12, 6))
        netflix_counts.plot(label="Netflix", color="red", ax=ax)
        prime_counts.plot(label="Amazon Prime", color="blue", ax=ax)
        ax.set_title("Yearly Release Trends: Netflix vs Amazon Prime")
        ax.set_xlabel("Release year")
        ax.set_ylabel("Number of catalog titles")
        ax.legend()
        plt.tight_layout()
        plt.show()

else:
    print("Invalid Code! Please enter 1, 2, 3, or 4.")
