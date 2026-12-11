"""Quick NumPy-based summary analysis of the cyber threats dataset."""

from pathlib import Path
import numpy as np


def run_analysis(csv_path: Path) -> None:
    """Load CSV data with NumPy and print key threat statistics."""
    data = np.genfromtxt(
        csv_path,
        delimiter=",",
        dtype=str,
        encoding="utf-8",
    )
    rows = data[1:]

    # Attack type frequency
    attack_types, attack_counts = np.unique(rows[:, 2], return_counts=True)
    top_attack_idx = np.argmax(attack_counts)
    print("Most frequent attack type:", attack_types[top_attack_idx])
    print("Attack count:", attack_counts[top_attack_idx])

    # Most targeted country
    countries, country_counts = np.unique(rows[:, 0], return_counts=True)
    top_country_idx = np.argmax(country_counts)
    print("Most targeted country:", countries[top_country_idx])
    print("Country incident count:", country_counts[top_country_idx])

    # Most targeted industry
    industries, industry_counts = np.unique(rows[:, 3], return_counts=True)
    top_industry_idx = np.argmax(industry_counts)
    print("Most targeted industry:", industries[top_industry_idx])
    print("Industry incident count:", industry_counts[top_industry_idx])

    # Financial loss metrics
    financial_loss = rows[:, 4].astype(float)
    print("Maximum financial loss:", np.max(financial_loss))
    print("Mean financial loss:", round(float(np.mean(financial_loss)), 2))
    print("Total financial loss:", round(float(np.sum(financial_loss)), 2))

    # Defense mechanism & vulnerability breakdown
    mechanisms, mech_counts = np.unique(rows[:, 8], return_counts=True)
    print("Most used defense mechanism:", mechanisms[np.argmax(mech_counts)])

    vulnerabilities, vuln_counts = np.unique(rows[:, 7], return_counts=True)
    print("Most common vulnerability:", vulnerabilities[np.argmax(vuln_counts)])


if __name__ == "__main__":
    default_csv = Path(__file__).resolve().parent.parent / "datasets" / "cyber_threats_2015_2024.csv"
    run_analysis(default_csv)
