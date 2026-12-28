# TGV Punctuality Analysis

**Data Analysis · Rail Transport · Service Reliability**

[![Python 3.12](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)](https://www.python.org/) [![pandas](https://img.shields.io/badge/pandas-Data_Analysis-150458?logo=pandas)](https://pandas.pydata.org/) [![Jupyter](https://img.shields.io/badge/Jupyter-Notebooks-F37626?logo=jupyter&logoColor=white)](notebooks/) [![SNCF](https://img.shields.io/badge/Data-SNCF_Open_Data-00876C)](https://ressources.data.sncf.com/explore/dataset/regularite-mensuelle-tgv-aqst/) [![Check TGV results](https://github.com/denoskume/tgv-punctuality-analysis/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/denoskume/tgv-punctuality-analysis/actions/workflows/tests.yml)

Comparison of **TGV services from Nantes to Paris-Montparnasse** across January–September 2025 and 2026 using SNCF Open Data.

**[View Interactive Dashboard](https://tgv-punctuality-dashboard.onrender.com/)** · **[Analysis Notebooks](notebooks/)** · **[Study Data](data/processed/tgv_cleaned.csv)** · **[KPI Table](outputs/tables/kpi_summary.csv)** · **[Results](docs/results.md)** · **[Figures](docs/figures.md)**

---

## Project at a Glance

| Arrival punctuality 2025 | Arrival punctuality 2026 | Change | Change excluding February |
|:---:|:---:|:---:|:---:|
| **88.36%** | **82.94%** | **−5.42 pp** | **−3.10 pp** |

In 2026, **266 more trains arrived late** despite 216 fewer trains running. February saw the largest drop in punctuality, from 92.20% to 64.89%.

![Monthly arrival punctuality from January to September, with a February 2026 low of 64.89%](outputs/figures/monthly_arrival_punctuality.png)

## Contents

- [Overview](#overview)
- [Dataset](#dataset)
- [Methodology](#methodology)
- [Experimental Protocol](#experimental-protocol)
- [Results](#results)
- [Technologies and Project Structure](#technologies-and-project-structure)
- [Installation and Usage](#installation-and-usage)
- [Reproducibility](#reproducibility)
- [Limitations and Future Work](#limitations-and-future-work)
- [References and Project Team](#references-and-project-team)

---

## Overview

### Problem statement

A passenger can experience less reliable service because more trains arrive late, delays last longer or more trains are cancelled. Each problem calls for a different operational response. A single punctuality figure cannot distinguish them.

**Research question** — How did service reliability change between the two periods, and how much of the punctuality gap remains outside February?

### Objectives

- Compare scheduled, cancelled and operated trains for the same route and calendar months.
- Separate delay frequency from the average time lost on delayed trains.
- Identify the months with the largest disruptions and examine their reported delay causes.

## Dataset

The [SNCF Voyageurs snapshot](data/raw/tgv.csv) contains **12,907 rows and 26 columns**, covering January 2018 through September 2026. A row represents one month on a directional route. The reverse journey is excluded.

The [study extract](data/processed/tgv_cleaned.csv) contains **18 rows and 17 columns**. Each period includes one observation for each month from January through September. Matching months avoids comparing nine months of 2026 with a full year of 2025.

## Methodology

### Data preparation

Parse the dates, select departures from `NANTES` arriving at `PARIS MONTPARNASSE`, and retain months 1–9 of each study year. The preparation notebook checks for missing or duplicate months before exporting the extract.

### Performance indicators

Let $S$ be scheduled trains, $C$ cancellations, $O=S-C$ operated trains and $A$ late arrivals. Sum the train counts across the selected months before calculating each rate. This gives each operated train the same weight in punctuality.

$$
\mathrm{Punctuality}=100\frac{O-A}{O}
\qquad
\mathrm{Cancellation\ rate}=100\frac{C}{S}
$$

Departure and arrival delay rates use operated trains as their denominator. Cancellations are measured against scheduled trains because cancelled services never enter the arrival count.

For delay duration, weight each monthly mean $d_m$ by the corresponding number of delayed trains $n_m$. Apply the calculation separately to departures and arrivals.

$$
\bar{d}=\frac{\sum_m n_m d_m}{\sum_m n_m}
$$

## Experimental Protocol

1. **Period comparison.** Calculate the 2026 value minus the 2025 value. Report rate differences in percentage points (pp).
2. **Monthly comparison.** Match each month across years to locate the largest gaps.
3. **Sensitivity check.** Remove February from both years and recompute punctuality from the remaining train counts.
4. **Delay diagnosis.** Compare the reported cause shares for February and June, the two highest cancellation months of 2026. For the period summary, give each month equal weight.

## Results

**Delay frequency.** The share of trains arriving late rose from 11.64% to 17.06%. Among late arrivals, the average delay fell from 44.81 to 43.59 minutes.

**Cancellations.** SNCF cancelled 105 of 5,473 scheduled trains in 2026, compared with 45 of 5,629 in 2025. The cancellation rate rose from 0.80% to 1.92%.

**Monthly comparison.** Punctuality fell in eight of the nine matched months. September was the exception, rising from 82.14% to 88.39%. Excluding February from both periods narrowed the gap by 2.32 percentage points.

### Reported delay causes

![Comparison of reported delay causes in February and June of both years](outputs/figures/critical_month_delay_causes.png)

In February 2026, external factors represented **81.82%** of reported delay causes. In June, station operations accounted for **53.56%**. These two months warrant separate investigations. The categories describe delays and cannot establish why trains were cancelled.

[Full results](docs/results.md) · [All seven figures](docs/figures.md)

## Technologies and Project Structure

| Tool | Role |
|---|---|
| Python 3.12, pandas, NumPy | Validate records, filter the route and aggregate indicators |
| Matplotlib, seaborn | Compare monthly trends and reported causes |
| JupyterLab | Run the five notebooks and inspect intermediate results |

| Location | Contents |
|---|---|
| [data/raw/](data/raw/) | Archived source file used for the analysis |
| [data/processed/](data/processed/) | Validated route extract |
| [notebooks/](notebooks/) | Five ordered analysis steps |
| [outputs/tables/](outputs/tables/) | Period totals, rates and changes |
| [outputs/figures/](outputs/figures/) | Monthly comparisons and delay cause charts |
| [docs/](docs/) | Results tables and figure gallery |
| [tests/](tests/) | Checks for the two CSV files and seven figures |

## Installation and Usage

Use Python 3.12. From a terminal, clone the repository and create an isolated environment.

```bash
git clone https://github.com/denoskume/tgv-punctuality-analysis.git
cd tgv-punctuality-analysis
python -m venv .venv
```

Activate it with `.\.venv\Scripts\Activate.ps1` in PowerShell or `source .venv/bin/activate` on macOS and Linux. Then install the [dependencies](requirements.txt).

```bash
python -m pip install -r requirements.txt
```

Start JupyterLab from the repository root with `python -m jupyterlab`. Open each notebook in the order below and choose **Run All**. The notebooks use paths relative to `notebooks/`.

| Notebook | Expected result |
|---|---|
| [01 · Data understanding](notebooks/01_data_understanding.ipynb) | Confirm the schema, route and month coverage |
| [02 · Data preparation](notebooks/02_data_preparation.ipynb) | Write 18 validated rows to `data/processed/tgv_cleaned.csv` |
| [03 · Performance analysis](notebooks/03_performance_analysis.ipynb) | Export seven indicators to `outputs/tables/kpi_summary.csv` |
| [04 · Monthly analysis](notebooks/04_monthly_performance_analysis.ipynb) | Generate five figures and compare both February scenarios |
| [05 · Delay diagnosis](notebooks/05_delay_diagnosis.ipynb) | Generate two figures comparing reported causes |

Use the included snapshot to reproduce the figures. A fresh export from SNCF may cover a different period or include revisions.

## Reproducibility

Run `python tests/test_analysis.py` from the repository root. The test runs the Python cells of all five notebooks in order in a temporary workspace. It compares both CSV outputs with the published values and checks that all seven PNG files are generated. Your working files remain unchanged.

## Limitations and Future Work

### Limitations

- Monthly aggregates cannot link a particular late departure to its arrival or identify a specific incident.
- A mean monthly cause share gives each month equal influence. It cannot be interpreted as the fraction of all delayed trains over nine months.
- The analysis covers one direction and two partial years. It cannot establish a network-wide trend.

### Future work

Compare the same nine months across earlier years to test how unusual February 2026 was. Where incident records are available, investigate the February and June disruptions separately.

## References and Project Team

### References

- [SNCF Voyageurs — Régularité mensuelle TGV par liaisons](https://ressources.data.sncf.com/explore/dataset/regularite-mensuelle-tgv-aqst/)
- [Archived CSV](data/raw/tgv.csv) · [Validated extract](data/processed/tgv_cleaned.csv)

Data © SNCF Voyageurs · [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/)

### Project author

**Denos Kume**

**MSc Control and Robotics**  
Data Science, Signal and Image Processing  
École Centrale de Nantes, France

[GitHub](https://github.com/denoskume) · [LinkedIn](https://www.linkedin.com/in/denoskume)
