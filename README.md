# Bank Client Churn Prediction 

Predicting which bank clients are likely to leave, and how much of the balance book is at risk. 

## Business question 

Which clients are most likely to close their accounts, and what drives that risk? 

## Data 

Bank customer churn dataset from Kaggle : 10,000 clients, with 'Exited' as that churn label.
The data isn't stored in this repo. Download it to 'data/churn.csv'.

## Status 

Work in progress : exploratory data analysis. 

## Setup 
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python src/eda.py
```