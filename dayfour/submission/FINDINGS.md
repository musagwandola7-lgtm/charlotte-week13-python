# Week 13 Class 5 - Chart findings

Student: Musa Umar Adamu

Repository PR URL: To be added after creating the pull request.

Dataset: synthetic_well_daily.csv (fictional data - not actual wells)

## Observation 1

The oil production chart shows that WELL-NORTH generally recorded higher oil production than WELL-SOUTH during the observation period. Production is measured in barrels per day (bpd).

## Observation 2

The pressure chart shows changes in pressure readings for both wells during the observation period. Pressure is measured in PSI and displayed using a logarithmic scale.

## Limitation

The dataset contains synthetic information and does not represent actual oilfield operations. The dashboard cannot establish the causes of production or pressure changes. Simulated downtime hours should not be treated as a validated Non-Productive Time (NPT) classification.

## Explain my code

I used Pandas to load, validate and clean the well operations data. I checked that all required columns were available. I used Matplotlib and Seaborn to create four charts, including a logarithmic pressure chart.

## Reproduce

Command run:

`python code/assessment_starter.py --input data/synthetic_well_daily.csv --output-dir outputs`

Output files created:

- outputs/well_health_dashboard.png
- outputs/well_health_dashboard.pdf

## Support and AI disclosure

I used ChatGPT for guidance with understanding the assignment, reviewing code, troubleshooting Python errors and preparing the submission. I ran the assessment tests and reviewed the generated dashboard.