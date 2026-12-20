# TGV Punctuality Analysis

[![Python 3.12](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)](https://www.python.org/) [![pandas](https://img.shields.io/badge/pandas-Data_Analysis-150458?logo=pandas)](https://pandas.pydata.org/) [![Jupyter](https://img.shields.io/badge/Jupyter-Notebooks-F37626?logo=jupyter&logoColor=white)](notebooks/) [![SNCF](https://img.shields.io/badge/Data-SNCF_Open_Data-00876C)](https://ressources.data.sncf.com/explore/dataset/regularite-mensuelle-tgv-aqst/)

This project uses SNCF Open Data to compare punctuality, cancellations and reported delay causes on TGV services from Nantes to Paris-Montparnasse.

Arrival punctuality fell from **88.36% to 82.94% (−5.42 percentage points)** between January–September 2025 and the same period in 2026. Excluding February from both periods, the gap remained at 3.10 points.

<a href="https://denoskume.github.io/portfolio/#/tgv/results" target="_blank" rel="noopener noreferrer">View results</a> · [Open the KPI table](outputs/tables/kpi_summary.csv)

## Quick start

Run these commands in a Python 3.12 environment.

```bash
git clone https://github.com/denoskume/tgv-punctuality-analysis.git
cd tgv-punctuality-analysis
python -m pip install -r requirements.txt
python -m jupyterlab
```

Open the [five notebooks](notebooks/) in numerical order.

<a href="https://denoskume.github.io/portfolio/#/tgv/methodology/implementation" target="_blank" rel="noopener noreferrer">Reproduction steps</a>

## Project documentation

<a href="https://denoskume.github.io/portfolio/#/tgv/overview" target="_blank" rel="noopener noreferrer">Overview</a> · <a href="https://denoskume.github.io/portfolio/#/tgv/data" target="_blank" rel="noopener noreferrer">Data</a> · <a href="https://denoskume.github.io/portfolio/#/tgv/methodology" target="_blank" rel="noopener noreferrer">Methodology</a> · <a href="https://denoskume.github.io/portfolio/#/tgv/results" target="_blank" rel="noopener noreferrer">Results</a> · <a href="https://denoskume.github.io/portfolio/#/tgv/discussion" target="_blank" rel="noopener noreferrer">Discussion</a>

[Analysis notebooks](notebooks/) · <a href="https://denoskume.github.io/portfolio/#/tgv/discussion/references" target="_blank" rel="noopener noreferrer">Sources and licence</a>

Data © SNCF Voyageurs · [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/)
