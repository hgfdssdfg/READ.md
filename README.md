# READ.md 
# Bank Marketing Direct Campaign Optimization & Term Deposit Prediction

**Team Name:** Team 27  
**Contributors:**  
- Leo Fajardo   
- Feodor Dronov 

---

## Objective and Motivation

### Dataset Details
- Dataset Name: Bank Marketing Dataset
- Source: UCI Machine Learning Repository
- Direct Download Link: [UCI Bank Marketing ZIP](https://archive.ics.uci.edu/static/public/222/bank+marketing.zip)
- Collection Period: May 2008 to November 2010
- Data Scale & Dimensions: 45,211 instances (`bank-full.csv`), 16 input features, and 1 binary target feature (`y`).
- Key Features:
  - Demographics: `age` (numeric), `job` (categorical: admin, blue-collar, entrepreneur, etc.), `marital` (categorical: married, single, divorced), `education` (categorical: primary, secondary, tertiary, unknown).
  - Financial Profile: `default` (credit in default: yes/no), `balance` (average yearly balance, in euros), `housing` (housing loan: yes/no), `loan` (personal loan: yes/no).
  - Campaign Dynamics: `contact` (communication type), `month`, `day`, `duration` (last contact duration in seconds; note: heavily predictive benchmark but must be handled carefully to avoid post-call leakage), `campaign` (number of contacts during campaign), `pdays`, `previous`, `poutcome` (outcome of previous campaign).
- Data Hygiene State: Semi-colon separated values (`;`). No explicit nulls, but frequent categorical `"unknown"` strings requiring encoding or imputation. Class distribution is heavily skewed/imbalanced (~11.7% `"yes"`, ~88.3% `"no"`).

### Motivation & Business Value
Financial institutions spend substantial resources operating outbound call centers. Cold-calling entire client rolls leads to high operational overhead and customer contact fatigue. By analyzing historical contact logs, we can isolate demographic and financial patterns that drive conversion. Building predictive classifications enables the bank to prioritize high-propensity leads, reducing total call volume while maintaining or boosting deposit acquisition rates.

### Core Questions, Expected Answers & Benefits

#### Research Question 1 (RQ1): Age Cohort Predictability & Variance
- Question: Which age brackets have the highest probability of subscription?
- Method of Analysis: Customers were divided into five age groups, and subscription rates were calculated for each group. The results were presented in a bar chart to visualize and compare subscription rates across the age groups. Additionally, a chi-square test of independence was performed to determine whether a statistically significant relationship existed between age group and subscription status.
- Benefit: Provides insight on the best age group to target when conducting cold calls, which could lead to a higher overall conversion rate.

#### Research Question 2 (RQ2): Existing Debt Burden vs. Probability of Investing
- Question: Are individuals with existing credit liabilities (housing loan, personal loan, or both) significantly less likely to open a term deposit than debt-free clients?
- Method of Analysis: Customers were categorized into four groups based on their housing and personal loan statuses. Subscription rates and odds ratios were calculated to compare the groups. The subscription rates were placed into a bar chart to visualize and compare across the four groups. Additionally, chi-square test of independence was performed to evaluate the statistical relationship between debt status and subscription behavior.
- Benefit: Provides insight on the impact loan status of an individual has on the probability of them subscribing to a CD. If the impact is significant then the cold calls could cater towards the group with the highest conversion rate, increasing probability of success.

#### Research Question 3 (RQ3): Liquid Account Balance Thresholds
- Question: What is the quantitative relationship between a customer's liquid average yearly account balancd and their probability of opening a term deposit?
- Method of Analysis: Customer account balances were divided into four approximately equal-sized quartiles, and subscription rates were calculated for each group. The results were presented in a bar chart to visualize the relationship between account balance and subscription behavior. Additionally, mean account balances and standard deviations were calculated and compared between subscribers and non-subscribers.
- Benefit: helps to establishes minimum balance thresholds for campaign targeting based on results, leading to a higher likelihood of success.

---

## Introduction & Context of Project
Direct marketing campaigns in retail banking face diminishing returns under mass-outreach models. The UCI Bank Marketing dataset presents a rich intersection of demographic markers, financial solvency metrics, and historical contact touchpoints collected across Portuguese banking operations during the 2008–2010 financial climate. 

Understanding how structural features—such as debt burden, liquid savings, and age cohorts—govern an individual's decision to lock capital into a term deposit provides actionable leverage. Through exploratory data analysis, hypothesis testing, and multivariate classification, this project identifies optimal lead scoring rules to drive efficiency in customer acquisition.

---

Results (Answers to the Questions)
## Results (Answers to the Questions)

### Question 1: Age Distribution

The team found that customers aged 65 and older had the highest likelihood of subscribing to a term deposit, followed in descending order by customers under 25, 55–64, 25–39, and 40–54.

*Table 1. Subscription rates across customer age groups.*

| Age Group | Count | Conversion Rate (%) |
|-----------|------:|--------------------:|
| Under 25  | 809   | 25.59 |
| 25–39     | 22553 | 11.68 |
| 40–54     | 16143 | 9.08  |
| 55–64     | 4896  | 13.09 |
| 65+       | 810   | 42.10 |

**Chi-Square Test of Independence Results:**

- Chi-square statistic: 991.997
- P-value: 1.936 × 10⁻²¹³
- Significance level: 0.05
- Statistical decision: Reject the null hypothesis.

The results indicate a statistically significant association between customer age group and term deposit subscription status.

See Figures 1 and 2 in the RESULTS folder for visuals supporting these findings.

Question 2: Credit Liability Analysis

Question 3: Liquid Balance Correlation



---

Conclusions
The investigation provided insight into how demographic characteristics and financial circumstances relate to customer subscription behavior. Understanding these relationships could help banks develop more targeted marketing strategies and allocate resources more effectively. 

---

References/Source files
 [UCI Bank Marketing ZIP](https://archive.ics.uci.edu/static/public/222/bank+marketing.zip)

