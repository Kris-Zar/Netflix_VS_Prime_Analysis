from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


data_dir = Path(__file__).resolve().parent
primeDf = pd.read_csv(data_dir / "Prime.csv")
netflixDf = pd.read_csv(data_dir / "Netflix.csv")


def content_counts(catalog):
    types = catalog["type"].astype("string").str.strip()
    movies = int(types.eq("Movie").sum())
    shows = int(types.eq("TV Show").sum())
    return [movies, shows, len(catalog) - movies - shows]


def valid_release_years(catalog):
    years = pd.to_numeric(catalog["release_year"], errors="coerce")
    # Calendar years must be whole numbers in the representable year range.
    years = years.loc[years.between(1, 9999)]
    return years.loc[years.mod(1).eq(0)].astype(int)


catalogs = [("Netflix", netflixDf), ("Amazon Prime", primeDf)]
content_labels = ["Movies", "TV Shows", "Other / missing"]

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
    for ax, (platform, catalog) in zip(axs, catalogs):
        counts = content_counts(catalog)
        if len(catalog) == 0:
            ax.text(0.5, 0.5, "No catalog titles", ha="center", va="center",
                    transform=ax.transAxes)
            ax.axis("off")
        else:
            nonzero = [(label, count) for label, count in zip(content_labels, counts)
                       if count > 0]
            ax.pie([count for label, count in nonzero],
                   labels=[label for label, count in nonzero],
                   autopct="%1.1f%%")
        ax.set_title(f"{platform} Content Distribution")
    plt.suptitle("Content Distribution: Netflix vs Amazon Prime")
    plt.tight_layout()
    plt.show()

elif choice == "2":
    for platform, catalog in catalogs:
        print(f"\n--- {platform} Content Details ---")
        print(f"Total Titles: {len(catalog)}")
        for label, count in zip(content_labels, content_counts(catalog)):
            print(f"{label}: {count}")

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
    netflix_years = valid_release_years(netflixDf)
    prime_years = valid_release_years(primeDf)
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
