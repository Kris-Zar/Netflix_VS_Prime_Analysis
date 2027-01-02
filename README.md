# 📊 Netflix vs Amazon Prime — Content Analysis

<div align="center">

*Comparative exploratory data analysis of Netflix and Amazon Prime Video catalogs*

[![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge&logo=plotly&logoColor=white)](https://matplotlib.org/)

</div>

---

## 📌 Overview

An interactive CLI-based exploratory data analysis comparing the content libraries of **Netflix** and **Amazon Prime Video**. The script loads both catalogs from CSV files and lets you explore content distribution, rating breakdowns, and yearly release trends through visualizations.

---

## ✨ Features

| Code | Analysis | Output |
|:---:|---|---|
| `1` | **Content Distribution** | Side-by-side pies for movies, TV shows and other/missing types; empty catalogs show a message |
| `2` | **Content Details** | Total titles and counts of movies, TV shows and other/missing types |
| `3` | **Rating Distribution** | Grouped bars on the same ten rating labels, ranked by combined count (missing ratings shown explicitly) |
| `4` | **Yearly Release Trends** | Line chart of titles released per year (the same 20 calendar years ending in the latest year across both snapshots; absent years shown as zero; missing, nonnumeric, fractional and out-of-range years excluded) |

---

## 📂 Project Structure

```
Netflix_VS_Prime_Analysis/
│
├── Netflix_Vs_Amazon.py     # Main analysis script
├── Netflix.csv              # Netflix catalog dataset
├── Prime.csv                # Amazon Prime catalog dataset
├── requirements.txt         # Python dependencies
├── tests/                   # Regression tests for the CLI
├── LICENSE                  # MIT License
└── README.md                # Project documentation
```

---

## 🚀 Getting Started

1. **Clone the repository**

```bash
git clone https://github.com/Kris-Zar/Netflix_VS_Prime_Analysis.git
cd Netflix_VS_Prime_Analysis
```

2. **Install dependencies**

```bash
pip install -r requirements.txt
```

3. **Run the analysis**

```bash
python Netflix_Vs_Amazon.py
```

4. **Enter a code (1–4)** to view the corresponding analysis. Invalid input displays an explanation rather than raising an exception.

The CSVs are loaded from the script directory, so you can also run the script using its absolute path from another working directory. These charts reflect the included catalog snapshots, not live streaming availability. Rating labels are compared as recorded, not mapped to age-equivalent categories; title counts are not normalized for catalog size.

---

## Run the tests

After installing the dependencies, run `python -m unittest discover -s tests -v` from the repository root. Tests use small temporary catalog fixtures and a non-interactive plot backend, so the bundled CSVs are not changed.

---

## 📦 Requirements

```
pandas
matplotlib
```

---

## 🛠️ Tech Stack

- **Python 3.x** — Core language
- **Pandas** — Data loading & manipulation
- **Matplotlib** — Visualization (pie charts, bar charts, line plots)

---

## 📜 License

This project is licensed under the [MIT License](./LICENSE).

---

## 👤 Author

**Parth Saxena** — [@Kris-Zar](https://github.com/Kris-Zar)

- 💼 [LinkedIn](https://www.linkedin.com/in/parth-saxena-dev)
- 📧 [lordzar79@gmail.com](mailto:lordzar79@gmail.com)
