Regime-Aware Market Conditions Analyzer

README

This project builds a regime-detection pipeline for financial markets and exports both CSV outputs and an interactive D3 network graph. It takes raw public market and macroeconomic data, converts all inputs to a common monthly frequency, engineers features, detects market regimes, labels them with interpretable economic categories, and visualizes the results.
Purpose
The goal is to study how equity and bond behavior changes across market conditions instead of assuming that returns, volatility, and diversification are constant over time. The project is designed as an analytical and visualization tool, not an investment advisory model.
Required input files

Place these files in the same folder as the Python script:
•	CPIAUCSL.csv 
•	FEDFUNDS.csv 
•	UNRATE.csv 
•	USREC.csv 
•	SP500.xlsx 
•	DGS10.xlsx 
•	fredgraph.xlsx 

What the code does

The script:

1.	Reads the raw datasets 
2.	Converts daily series to month-end monthly values 
3.	Aligns all datasets by common month-end dates 
4.	Builds features such as equity returns, approximate bond returns, rolling volatility, drawdowns, inflation, yield-curve slope, and equity-bond correlation 
5.	Detects regimes using a Gaussian Mixture Model plus structural segmentation 
6.	Assigns macro labels such as Recession, Inflation Shock, Policy Easing, Stable Growth, and Mixed / Transition 
7.	Assigns asset-behavior labels such as Equity Leadership, Bond Leadership, Flight to Safety, and Cross-Asset Stress 
8.	Writes CSV outputs and an interactive D3 HTML graph 
Output files

Running the script creates:

•	Market_regime_inputs_monthly.csv, aligned monthly input data 
•	market_regime_features_monthly.csv, engineered feature dataset 
•	market_regime_assignments.csv, month-level regime assignments and labels 
•	market_regime_summary.csv, regime-level summary statistics 
•	market_regime_network_d3_interactive.html, interactive network graph
 
Interactive graph
The HTML graph shows:

•	Blue nodes for detected regimes 
•	Yellow nodes for macro environments 
•	Green nodes for asset-behavior states 

Larger regime nodes indicate longer or more stressful regimes. Darker blue regimes indicate higher equity volatility. Solid gray links show stronger relationships, while dashed green links show weaker or transition relationships. The graph supports dragging, pinning, zooming, panning, and hover tooltips.

How to run
Run the script from the project folder:

python Regime-Aware Market Conditions Analyzer.py

If needed, install dependencies with:
pip install pandas numpy scikit-learn openpyxl

How it addresses the project

The model addresses the proposal by showing that market behavior is regime-dependent. It identifies changing states in financial markets, links them to macroeconomic conditions, and shows how equities and bonds behave differently across those states. This helps explain when diversification works, when it weakens, and how macro conditions relate to asset performance.
Notes: Monthly frequency is used because it aligns better with macroeconomic data and improves interpretability. If the script returns an empty dataset, check that the files are named correctly, and stored in the right folder.

