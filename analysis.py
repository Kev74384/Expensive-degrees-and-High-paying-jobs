from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import qrcode

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

def plot(file, category, value, title, ylabel, output):
    df = pd.read_csv(ROOT / "data" / file)
    ax = df.plot.bar(x=category, y=value, legend=False, figsize=(9, 5))
    ax.set_title(title)
    ax.set_ylabel(ylabel)
    ax.set_xlabel("")
    ax.tick_params(axis="x", rotation=20)
    ax.bar_label(ax.containers[0], fmt="$%g")
    plt.tight_layout()
    plt.savefig(OUT / output, dpi=180)
    plt.close()
    print(df.to_string(index=False))

if __name__ == "__main__":
    plot("education_earnings.csv", "education_level", "median_weekly_earnings_usd", "Median weekly earnings by education (2025)", "USD per week", "education_earnings.png")
    plot("major_earnings.csv", "major", "median_annual_earnings_usd", "Selected early-career earnings by major (2024)", "USD per year", "major_earnings.png")
    qrcode.make("https://github.com/Kev74384/Expensive-degrees-and-High-paying-jobs").save(OUT / "repository_qr.png")
    print("Tuition–earnings correlation: not estimable from supplied data.")
