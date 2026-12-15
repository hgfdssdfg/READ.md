# Banker Loans — Project Proposal

**Team:** Team 27  
**Contributors:** Leo Fajardo and Feodor Dronov

## Dataset

- **Dataset:** [Bank Marketing — UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/222/bank+marketing)
- **Download:** [Bank Marketing ZIP](https://archive.ics.uci.edu/static/public/222/bank+marketing.zip)
- **Collection period:** May 2008 to November 2010
- **Target variable:** `y` — whether the client subscribed to a term deposit.

## Objective and Motivation

We selected this dataset because we were interested in how banks can use historical data to identify customers who are more likely to subscribe to a term deposit. The data relates to direct marketing campaigns conducted through telephone calls by a Portuguese banking institution.

By analyzing information collected during these campaigns, we hope to identify customer characteristics associated with successful calls. Targeting customers who are more likely to subscribe could reduce the number of cold calls required and the associated operating costs. We also hope to estimate subscription probabilities and explore whether campaign data could be used to evaluate caller performance.

## Proposed Research Questions

### Question 1: Customer Characteristics

What characteristics are most related to the success of a call, and what combination of these characteristics has the highest success rate?

We propose comparing customer characteristics with subscription outcomes to identify the characteristics associated with the highest success rates and potentially improve campaign targeting.

### Question 2: Age and Subscription Variability

What age range is most likely to subscribe, and which age range exhibits the highest standard deviation?

We initially expect younger customers to exhibit greater variability and older customers to be more predictable, potentially with lower success rates. We propose using the age and subscription outcome columns to investigate this question.

### Question 3: Existing Loans

Are customers more likely to agree to a term deposit if they already have a housing loan or a personal loan?

We propose examining housing and personal loan status to determine whether existing loans are associated with subscription behavior, or whether customers without loans are more likely to have money available for a term deposit.

### Question 4: Account Balance

How many customers with sufficient funds for a term deposit actually subscribe?

We propose examining the balance column to determine whether account balance is associated with subscription success rates.

## Proposed Analysis and Feasibility

| Question | Associated features | Potential for an answer |
| --- | --- | --- |
| 1 | Age, job, marital status, education, default, balance, loan type, loan duration, call date | No — not identified as feasible in the original proposal. |
| 2 | Age | Yes — proposed t-test comparing age averages and subscription outcomes. |
| 3 | Loan type | Yes — proposed chi-square test to investigate differences associated with housing and personal loans. |
| 4 | Balance | Yes — investigate whether available funds are associated with subscription outcomes. |

## Preliminary Visualizations

The following figures are preserved from the original proposal. They represent preliminary exploration rather than final project results.

### Subscription Outcomes and Age Distribution

![Original preliminary subscription outcome and age distribution charts](figures/preliminary-page-3.png)

### Loan Status and Subscription Outcomes

![Original preliminary loan and subscription outcome chart](figures/preliminary-page-4.png)

---

*This document is a lightly edited Markdown conversion of the original project proposal. The proposed questions, methods, and preliminary figures are retained to document the initial project plan.*
