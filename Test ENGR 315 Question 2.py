from scipy.stats import ttest_1samp, ttest_ind, chisquare, norm
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

file_path = "C:\\Users\\jacke\\OneDrive - James Madison University\\Documents\\ENGR315-project-mega-millions\\Mega-Millions.csv"

dataframe = pd.read_csv(file_path)

def sig_diff (dataframe, alpha=0.05):
    df = dataframe.copy()

    # 1) Sum the 5 winning numbers
    df["Sum"] = df["Winning Numbers"].str.split().apply(lambda nums: sum(int(n) for n in nums ))

    # 2) Label each drawing as Tuesday or Friday from its date
    df["Weekday"] = pd.to_datetime(df["Draw Date"]).dt.day_name()

    tuesday = df.loc[df["Weekday"] == "Tuesday", "Sum"]
    friday = df.loc[df["Weekday"] == "Friday", "Sum"]

    # 3) Average the sums for each day
    tue_avg, fri_avg = tuesday.mean(), friday.mean()

    # 4) Compare with an independent t-test
    t_stat, p_value = ttest_ind(tuesday, friday)

    print(f"Tuesday Average: {tue_avg:.2f}")
    print(f"Friday Average: {fri_avg:.2f}")
    print(f"t = {t_stat:.3f}, p = {p_value:.4f}")

    #5) Plot the two groups
    fig, axes = plt.subplots(1, 2, figsize=(11, 4))

    #Histogram of the sums for each day
    axes[0].hist(tuesday, bins=30, alpha=0.6, label="Tuesday")
    axes[0].hist(friday, bins=30, alpha=0.6, label="Friday")
    axes[0].axvline(tue_avg, color="C0", linestyle="--")
    axes[0].axvline(fri_avg, color="C1", linestyle="--")
    axes[0].set_xlabel("Sum of 5 Winning Numbers")
    axes[0].set_ylabel("Number of Drawings")
    axes[0].set_title("Distribution of Sums")
    axes[0].legend()

    # Box plot comparison
    axes[1].boxplot([tuesday, friday], tick_labels=["Tuesday", "Friday"])
    axes[1].set_ylabel("Sum of 5 Winning Numbers")
    axes[1].set_title(f"Tuesday vs Friday (p = {p_value:.4f})")

    plt.tight_layout()
    plt.show()

    return p_value < alpha             # True if the difference is significant

print(sig_diff(dataframe))