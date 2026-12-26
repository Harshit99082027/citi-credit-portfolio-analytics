# Post-Implementation ECM Strategy Variance Tracker
Simulated scenario inputs (18,000 accounts). Run `python3 analysis.py`.
Finding: actual 30+ 2.95% vs expected 2.05%; mix shift explains 0.23pp, within-segment rate deterioration 0.67pp; near-prime and thin-file drive 64.7% of variance; attrition 2.7% vs 2.0% expected.
Action: tighten thin-file lines and near-prime eligibility instead of rolling back the whole strategy.
Scenario impact: recovering half the segment rate gap closes 0.29pp of delinquency variance.
