# READ.md 
# Bank Marketing Campaign Optimization & Term Deposit Subscription Analysis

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
Financial institutions spend substantial resources operating outbound call centers. Cold-calling entire client rolls leads to high operational overhead and customer contact fatigue. By analyzing historical contact logs, we can isolate demographic and financial patterns that drive conversion. Identifying customer characteristics associated with higher subscription rates could enable banks to prioritize potential customers, reducing call volume while maintaining or improving deposit acquisition rates.

### Core Questions, Expected Answers & Benefits

#### Research Question 1 (RQ1): Age Cohort Predictability
- Question: Which age brackets have the highest probability of subscription?
  
- Method of Analysis: Customers were divided into five age groups, and subscription rates were calculated for each group. The results were presented in a bar chart to visualize and compare subscription rates across the age groups. Additionally, a chi-square test of independence was performed to determine whether a statistically significant relationship existed between age group and subscription status. A Pearson residual heatmap was also generated to visualize the differences between observed and expected subscription frequencies and identify which age groups contributed most to the chi-square statistic.
  
- Benefit: Provides insight on the best age group to target when conducting cold calls, which could lead to a higher overall conversion rate.

#### Research Question 2 (RQ2): Existing Debt Burden vs. Probability of Investing
- Question: How does the presence of existing housing and personal loans relate to a customer's likelihood of subscribing to a term deposit?
  
- Method of Analysis: Customers were categorized into four groups based on their housing and personal loan statuses. Subscription rates and odds ratios were calculated to compare the groups. The subscription rates were placed into a bar chart to visualize and compare across the four groups. Additionally, chi-square test of independence was performed to evaluate the statistical relationship between debt status and subscription behavior. Similar to RQ1, a Pearson residual heatmap was generated to further interpret the chi-square results across the four debt categories.
  
- Benefit: Provides insight on the impact loan status of an individual has on the probability of them subscribing to a CD. If the impact is significant then the cold calls could cater towards the group with the highest conversion rate, increasing probability of success.

#### Research Question 3 (RQ3): Liquid Account Balance Thresholds
- Question: What is the quantitative relationship between a customer's liquid average yearly account balance and their probability of opening a term deposit?
- Method of Analysis: Customer account balances were divided into four approximately equal-sized quartiles, and subscription rates were calculated for each group. The results were presented in a bar chart to visualize the relationship between account balance and subscription behavior. Additionally, mean account balances and standard deviations were calculated and compared between subscribers and non-subscribers.
- Benefit: Helps to establish minimum balance thresholds for campaign targeting based on results, leading to a higher likelihood of success.

---

## Introduction & Context of Project
Direct marketing campaigns in retail banking face diminishing returns under mass-outreach models. The UCI Bank Marketing dataset presents a rich intersection of demographic markers, financial solvency metrics, and historical contact touchpoints collected across Portuguese banking operations during the 2008–2010 financial climate. 

Understanding how structural features—such as debt burden, liquid savings, and age cohorts—govern an individual's decision to lock capital into a term deposit provides actionable leverage. Through exploratory data analysis and hypothesis testing, this project identifies demographic and financial characteristics associated with higher subscription rates to support more effective customer targeting.

---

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

See Figures 1 and 2 in the FIGURES folder for visuals supporting these findings. The Pearson residual heatmap in Figure 2 demonstrates that customers aged 65 and older and customers under 25 exhibited higher subscription frequencies than expected under the null hypothesis.

### Question 2: Debt Status and Subscription Behavior

The team found that individuals that had no outstanding loan balances are more likely to subscribe to a term deposit than those who did. Additionally, customers with only personal loans and those with only housing loans exhibited similar conversion rates.

*Table 2. Subscription rates and odds ratios across debt groups.*

| Debt Status | Count | Conversion Rate (%) | Odds Ratio |
|-------------|------:|--------------------:|-----------:|
| No Loans | 17204 | 18.22 | 1.000 |
| Personal Loan Only | 2877 | 7.61 | 0.370 |
| Housing Loan Only | 20763 | 8.04 | 0.393 |
| Both Loans | 4367 | 6.07 | 0.290 |

**Chi-Square Test of Independence Results:**

- Chi-square statistic: 1157.945
- Degrees of freedom: 3
- P-value: 9.765 × 10⁻²⁵¹
- Significance level: 0.05
- Statistical decision: Reject the null hypothesis.

The results indicate a statistically significant association between existing loan obligations and term deposit subscription status.

**Odds Ratio Results:**

Using customers without loans as the reference group, customers with personal loans only exhibited approximately 63.0% lower subscription odds, customers with housing loans only exhibited 60.7% lower subscription odds, and customers with both types of loans exhibited 71.0% lower subscription odds.

See Figures 3, 4, and 5 in the FIGURES folder for visuals supporting these findings. The Pearson residual heatmap in Figure 5 illustrates that customers without existing loans exhibited substantially more subscriptions than expected, while all three groups with existing loans exhibited fewer than expected.


### Question 3: Account Balance and Subscription Behavior

The team identified a positive relationship between liquid account balance and subscription likelihood. The groups with higher average balances had a greater chance of subscribing to a term deposit compared to those with lower.

*Table 3. Subscription rates across account balance quartiles.*

| Balance Quartile | Account Balance Range (€) | Count | Conversion Rate (%) |
|------------------|---------------------------|------:|--------------------:|
| Q1 (Lowest) | -8,019 to 72 | 11317 | 7.24 |
| Q2 | 73 to 448 | 11291 | 10.89 |
| Q3 | 449 to 1,428 | 11306 | 12.52 |
| Q4 (Highest) | 1,429 to 102,127 | 11297 | 16.15 |

**Mean Account Balance and Standard Deviation Results:**

*Table 4. Account balance statistics by subscription status.*

| Subscription Status | Mean Balance (€) | Standard Deviation (€) |
|---------------------|-----------------:|-----------------------:|
| Subscribed | 1,804.27 | 3,501.10 |
| Not Subscribed | 1,303.71 | 2,974.20 |

Customers who subscribed exhibited an average account balance approximately 38.4% higher than those who did not subscribe. Subscribers also exhibited a higher standard deviation, indicating greater variability in their account balances.

The increasing conversion rates across balance quartiles suggest a positive association between account balance and term deposit subscription behavior. However, the large standard deviations indicate considerable variability in account balances within both subscription groups.

See Figures 6 and 7 in the FIGURES folder for visuals supporting these findings. These figures illustrate conversion rates across account balance quartiles and mean account balances with standard deviations, respectively.


---

## Conclusions

This investigation provided insight into how demographic characteristics and financial circumstances relate to customer subscription behavior. Understanding these relationships could help banks develop more targeted marketing strategies and allocate resources more effectively in hopes of increasing subscription likelihood during cold calls.

The analysis showed that customers aged 65 and older, customers without existing housing or personal loans, and customers with account balances above €1,428 exhibited the highest conversion rates within their respective categories. The 65+ age group exhibited a conversion rate approximately 16.5 percentage points higher than the second-highest age group, with the overall association between age and subscription behavior supported by the chi-square test of independence. The group with no loans exhibited a conversion rate of 18.22%, which was more than double that of the next-highest group, with the relationship between loan status and subscription behavior supported by the chi-square test of independence and odds ratio results. Finally, the quartile with the highest account balances exhibited the highest conversion rate among the four, with conversion rates consistently increasing across account balance quartiles.

These customer groups could be prioritized by banks to potentially achieve higher conversion rates during cold calls while limiting operational overhead and customer contact fatigue. However, further analysis could investigate the combined influence of these characteristics to develop more effective marketing strategies. Overall, this investigation demonstrated the value of computational methods and statistical analysis in supporting data-driven business decisions.       

---
## Individual Reflections

#### Leo Fajardo:

I enjoyed this process; I always find it interesting to see how the things we learn through our courses can be applicable in real world scenarios. In this case, this is as real world as it gets, being able to analyze a data set to help a company with its endeavors using the same lessons we learned throughout the semester. What surprised me the most was how high the 25 and below age group was in its conversion rate. I assumed prior that there was a good chance that 65+ could be the highest category, but I did not expect the 25 and under to be the runner-up. Through this project, I learned the importance of selecting appropriate statistical methods and utilizing effective visuals to communicate the results. If I had to do this project again, I would spend more time with the questions we chose to answer to allow a wider variety of coding methods to be used to analyze the data set. We learned much more in this course than what was used to analyze this data set, so showing more of the semester material would be beneficial.

I feel much more confident in my programming and computational analysis than I did in the beginning of the semester. I have only worked with Python in very basic assignments early on in my time here at JMU, but I had never created new code to accomplish a task. It was helpful to take a course that goes more in depth into this coding language, as it is a skill that could prove to be beneficial in the future as I look into potential career paths. I've had less workload this semester compared to previous ones, so having weekly and various culminative assignments that require time to complete has been helpful in keeping me in a focused mindset.

I think that this is an excellent concluding assignment for this course. It is an effective combination, giving students the freedom to choose a dataset that could be catered to their own interests, while giving real world experience in analyzing a dataset, which is important for various companies and organizations. I believe that the lectures and assignments were very helpful in preparing us for this project, and having access to the lecture slides made it easy to revisit information covered throughout the course. Overall, I believe that this assignment was well designed and allowed students to apply what they learned throughout the semester while independently determining the most appropriate computational methods for analyzing their chosen dataset.

#### Feodor Dronov:
This whole project was a little different than the projects that I've done in the past. We had to basically create our own project using the things we learned in class. I think it was cool when we could apply what we learned in class to an actual data set that we had interest in. When doing the homework's, we would be given all the information that was necessary for the assignment, and we were given a method of applying or testing the given data. Here we found a random data set where we had to make sure we could answer our questions with it, then use different methods and or ways of analyzing the data to make it answer the questions that we need. I was surprised on the many different ways of solving the problem and all the different limitations to each of the tests. 

With the questions asked the thing I learned most was that people are scared of making risks. When we look at the age of people who subscribed we can see that people when young often the same financial backbone as someone may not have older may have. Same with the amount of money in these people's bank accounts. I guess people who do not have dispensable money laying around may be less likely to set some aside for the future. There were many more questions that we could have came up with like are these people with more money also older? If so our tests are a bit repetitive because it is roughly putting the same people into the same categories. Once we started answering these questions, i've come to realization that our models that we used were very low and shallow. To have a greater analysis on the behaviors of people who invest or are willing to spend money we would need to run these tests against each other to see if the highest categories for each question were the same people or not. 

This project opened my eyes a bit where I was able to see that my time in JMU is in my hands. I can either make the most of it or spend it on things that are not important. In this project I was able to see that implementing the things I learned in class is really easy and realistically I'm able to do in my free time. Maybe I write some code for another project of my own to do some research. As far as the feed back goes, I don't know how to improve on it but, I didn't really see how this class prepared me for anything engineering related. I wish it taught us how computational methods help engineers. 


References/Source files
 [UCI Bank Marketing ZIP](https://archive.ics.uci.edu/static/public/222/bank+marketing.zip)

