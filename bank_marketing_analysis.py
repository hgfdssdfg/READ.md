import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import chi2_contingency
from pathlib import Path

# ==========================================
# LOAD DATA
# ==========================================

def load_data(filename):

    # Locate CSV file in the same folder as the script
    script_dir = Path(__file__).resolve().parent
    filepath = script_dir / filename

    df = pd.read_csv(filepath, sep=";")

    # Convert yes/no to 1/0
    df["subscribed"] = (df["y"] == "yes").astype(int)

    return df

def plot_chi_square_residuals(table, expected, title):

    # Calculate standardized Pearson residuals
    residuals = (
        table.to_numpy() - expected
    ) / np.sqrt(expected)

    limit = np.abs(residuals).max()

    plt.figure(figsize=(8, 5))

    plt.imshow(
        residuals,
        cmap="RdBu",
        aspect="auto",
        vmin=-limit,
        vmax=limit
    )

    plt.colorbar(label="Pearson Residual")

    plt.xticks(
        range(len(table.columns)),
        ["Not Subscribed", "Subscribed"]
    )

    plt.yticks(
        range(len(table.index)),
        table.index.astype(str)
    )

    # Display residual values inside each cell
    for i in range(residuals.shape[0]):
        for j in range(residuals.shape[1]):

            plt.text(
                j, i,
                f"{residuals[i, j]:.2f}",
                ha="center",
                va="center",
                color="white" if abs(residuals[i, j]) > limit / 2
                else "black"
            )

    plt.title(title)
    plt.tight_layout()

# ==========================================
# RQ1: AGE GROUP ANALYSIS
# ==========================================

def research_question_1(df):

    print("\nRESEARCH QUESTION 1")

    bins = [0, 25, 40, 55, 65, np.inf]

    labels = [
        "Under 25", "25-39", "40-54", "55-64", "65+"
    ]

    df["age_group"] = pd.cut(
        df["age"],
        bins=bins,
        labels=labels,
        right=False
    )

    results = df.groupby(
        "age_group", observed=True
    )["subscribed"].agg(["mean", "count"])

    results["conversion_rate"] = results["mean"] * 100

    print("\nAge group results:")
    print(results)

    print("\nHighest conversion group:")
    print(results["mean"].idxmax())


    # Chi-square test comparing age groups
    table = pd.crosstab(
        df["age_group"], df["subscribed"]
    )

    chi2, p_value, dof, expected = chi2_contingency(table)

    print("\nChi-square:", chi2)
    print("P-value:", p_value)

    if p_value < 0.05:
        print("Reject the null hypothesis.")
    else:
        print("Fail to reject the null hypothesis.")

    # Create age group conversion rate graph
    plt.figure()

    plt.bar(
        results.index.astype(str),
        results["conversion_rate"]
    )

    plt.xlabel("Age Group")
    plt.ylabel("Conversion Rate (%)")
    plt.title("Conversion Rate by Age Group")
    plt.tight_layout()

    plot_chi_square_residuals(
    table,
    expected,
    "Chi-Square Residuals by Age Group"
)   

# ==========================================
# RQ2: DEBT AND SUBSCRIPTION
# ==========================================

def research_question_2(df):

    print("\nRESEARCH QUESTION 2")

    # Create four debt categories
    df["debt_group"] = (
        df["housing"] + "_" + df["loan"]
    )

    results = df.groupby("debt_group")[
        "subscribed"
    ].agg(["mean", "count"])

    results["conversion_rate"] = results["mean"] * 100

    print("\nDebt group results:")
    print(results)

    # Chi-square test
    table = pd.crosstab(
        df["debt_group"],
        df["subscribed"]
    )

    chi2, p_value, dof, expected = chi2_contingency(table)

    print("\nChi-square:", chi2)
    print("P-value:", p_value)

    if p_value < 0.05:
        print("Reject the null hypothesis.")
        print("Debt status and subscription are associated.")
    else:
        print("Fail to reject the null hypothesis.")

    # Calculate odds ratio relative to no debt
    no_debt = df[
        (df["housing"] == "no") &
        (df["loan"] == "no")
    ]

    p0 = no_debt["subscribed"].mean()
    odds0 = p0 / (1 - p0)

    for group in results.index:

        p = results.loc[group, "mean"]
        odds = p / (1 - p)
        odds_ratio = odds / odds0

        print(group, "Odds Ratio:", odds_ratio)
            # Create graph comparing debt groups
    plt.figure()

    debt_labels = {
        "no_no": "No Loans",
        "no_yes": "Personal Only",
        "yes_no": "Housing Only",
        "yes_yes": "Both Loans"
    }

    plt.bar(
        results.index.map(debt_labels),
        results["conversion_rate"]
    )

    plt.xlabel("Debt Status")
    plt.ylabel("Conversion Rate (%)")
    plt.title("Conversion Rate by Debt Status")
    plt.tight_layout()
     # Calculate odds ratios for all debt groups
    odds_ratios = (
        results["mean"] / (1 - results["mean"])
    ) / odds0

    # Create odds ratio plot
    plt.figure(figsize=(8, 5))

    plt.scatter(
        odds_ratios,
        results.index.map(debt_labels)
    )

    # Reference line representing equal odds
    plt.axvline(
        x=1,
        color="red",
        linestyle="--",
        label="Reference: No Loans"
    )

    # Display odds ratio values
    for i, value in enumerate(odds_ratios):

        plt.text(
            value + 0.02,
            i,
            f"{value:.2f}",
            va="center"
        )

    plt.xlabel("Odds Ratio")
    plt.ylabel("Debt Status")
    plt.title("Subscription Odds Relative to Debt-Free Customers")
    plt.legend()
    plt.grid(axis="x", alpha=0.3)
    plt.tight_layout()

    # Create chi-square residual heatmap
    plot_chi_square_residuals(
        table.rename(index=debt_labels),
        expected,
        "Chi-Square Residuals by Debt Status"
    )



# ==========================================
# RQ3: ACCOUNT BALANCE
# ==========================================

def research_question_3(df):

    print("\nRESEARCH QUESTION 3")

    # Divide account balances into quartiles
    df["balance_group"] = pd.qcut(
        df["balance"], 4, duplicates="drop"
    )

    results = df.groupby(
        "balance_group", observed=True
    )["subscribed"].agg(["mean", "count"])

    results["conversion_rate"] = results["mean"] * 100

    print("\nBalance quartile results:")
    print(results)

    # Compare balance statistics
    subscribed = df[df["subscribed"] == 1]["balance"]
    not_subscribed = df[df["subscribed"] == 0]["balance"]

    print("\nMean balance of subscribed customers:")
    print(subscribed.mean())

    print("\nMean balance of non-subscribed customers:")
    print(not_subscribed.mean())

    print("\nStandard deviations:")
    print("Subscribed:", subscribed.std())
    print("Not subscribed:", not_subscribed.std())

   # Conversion rate by account balance quartile
    plt.figure()

    plt.bar(
        ["Q1 (Lowest)", "Q2", "Q3", "Q4 (Highest)"],
        results["conversion_rate"]
    )

    plt.xlabel("Account Balance Quartile")
    plt.ylabel("Conversion Rate (%)")
    plt.title("Conversion Rate by Account Balance Quartile")
    plt.tight_layout()

    # Calculate mean balances
    means = [
        subscribed.mean(),
        not_subscribed.mean()
    ]

    # Calculate standard deviations
    standard_deviations = [
        subscribed.std(),
        not_subscribed.std()
    ]

    # Compare mean balances and variability
    plt.figure(figsize=(8, 5))

    plt.errorbar(
    ["Subscribed", "Not Subscribed"],
    means,
    yerr=standard_deviations,
    fmt="o",
    markersize=8,
    capsize=8
)

plt.ylabel("Account Balance (€)")
plt.xlabel("Subscription Status")
plt.title("Mean Account Balance by Subscription Status (±1 SD)")

plt.axhline(y=0, color="black", linewidth=0.8)

plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

# ==========================================
# MAIN FUNCTION
# ==========================================

def main():

    df = load_data("bank-full.csv")

    print("Total customers:", len(df))

    print("Overall conversion rate:")
    print(df["subscribed"].mean() * 100)

    research_question_1(df)
    research_question_2(df)
    research_question_3(df)

   
    plt.show()


main()
