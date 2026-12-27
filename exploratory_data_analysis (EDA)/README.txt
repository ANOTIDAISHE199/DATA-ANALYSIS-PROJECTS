Titanic Survival Analysis

An exploratory data analysis of who was most likely to survive the Titanic disaster.

Question
Which passengers were most likely to survive, and why?

Dataset
Kaggle Titanic train.csv: 891 passengers, 12 columns.
https://www.kaggle.com/competitions/titanic

Tools
Python, pandas, matplotlib, seaborn, Jupyter Notebook

Data cleaning
| Issue | Action | Why |
|---|---|---|
| Age: 177 missing | Filled with the median age of each Pclass and Sex group | Age differs between groups, and the median isn't skewed by outliers |
| Embarked: 2 missing | Filled with the most common port | Only 2 rows affected |
| Cabin: 687 missing (~77%) | Dropped the column | Too sparse to fill reliably |
| Duplicates | None found | |
| Fare outliers (max 512 vs median 14) | Kept | Real first-class fares, not errors |

Other steps:
created familySize (SibSp + Parch + 1),
converted Sex and Embarked to categories,
dropped PassengerId, Name and Ticket.

Key findings

Sex: about 74% of women survived, compared with about 19% of men.
Class: survival fell from about 63% in first class to 47% in second and 24% in third.
Age: children had better survival odds than adults.
Family size: passengers in groups of 2 to 4 did better than solo travelers or large families.
Correlations: Survived is most strongly linked to Pclass (negative) and Fare (positive).

Charts
Survival by sex
Survival by class

Limitations
This analysis is descriptive. Correlation does not show cause, and the Age values I filled in are estimates.

Next steps
Build a logistic regression model with scikit-learn to predict survival.

How to run
1. Download...train.csv from Kaggle into this folder.
2. Run...pip install pandas matplotlib seaborn.
3. Open...exploratory_data_analysis.ipynb and choose Run All.