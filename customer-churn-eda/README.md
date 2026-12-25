# Customer churn exploratory data analysis

I examine customer engagement and observed 30-day churn using Python, pandas and Matplotlib. The dataset contains 1,000 reproducible synthetic customer records.

![Computed churn analysis dashboard](analysis_preview.png)

## Findings

- 368 of 1,000 records churned (36.8%).
- Churn is compared across recency and support-ticket bands, with sample sizes reported alongside rates.
- These descriptive associations are not causal findings or performance claims about a predictive model.

## Reproduce

```bash
python -m pip install -r requirements.txt
python analysis.py
```

[Dataset](customers.csv) | [Python script](analysis.py) | [Jupyter notebook](customer_churn_eda.ipynb) | [Analysis results](outputs/)

The script checks unique IDs, valid labels, missingness and aggregation reconciliation, creates cohort summaries, and exports chart images. The notebook contains the same executable workflow.
