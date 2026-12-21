# TGV Punctuality Analysis

[![Python 3.12](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)](https://www.python.org/) [![pandas](https://img.shields.io/badge/pandas-Data_Analysis-150458?logo=pandas)](https://pandas.pydata.org/) [![Jupyter](https://img.shields.io/badge/Jupyter-Notebooks-F37626?logo=jupyter&logoColor=white)](notebooks/) [![SNCF](https://img.shields.io/badge/Data-SNCF_Open_Data-00876C)](https://ressources.data.sncf.com/explore/dataset/regularite-mensuelle-tgv-aqst/)

[KPI table](outputs/tables/kpi_summary.csv) · [Analysis notebooks](notebooks/) · [Study data](data/processed/tgv_cleaned.csv)

---

## 1. Project Overview

This project uses SNCF Open Data to compare punctuality, cancellations and reported delay causes on TGV services from Nantes to Paris-Montparnasse. It covers January through September in both 2025 and 2026.

> **Key result**  
> Arrival punctuality fell from **88.36% to 82.94%**, a drop of **5.42 percentage points**. February 2026 was the weakest month. Removing February from both periods still leaves a **3.10-point gap**.

![Monthly arrival punctuality from January to September, with a February 2026 low of 64.89%](outputs/figures/monthly_arrival_punctuality.png)

## 2. Problem Statement

A passenger can experience less reliable service because more trains arrive late, delays last longer or more trains are cancelled. Each problem calls for a different operational response. A single punctuality figure cannot distinguish them.

**Research question** — How did service reliability change between the two periods, and how much of the punctuality gap remains outside February?

## 3. Objectives

- Compare scheduled, cancelled and operated trains for the same route and calendar months.
- Separate delay frequency from the average time lost on delayed trains.
- Identify the months with the largest disruptions and examine their reported delay causes.

## 4. Technologies Used

| Tool | Role |
|---|---|
| Python 3.12, pandas, NumPy | Validate records, filter the route and aggregate indicators |
| Matplotlib, seaborn | Compare monthly trends and reported causes |
| JupyterLab | Run the five notebooks and inspect intermediate results |

## 5. Dataset

The [SNCF Voyageurs snapshot](data/raw/tgv.csv) contains **12,907 rows and 26 columns**, covering January 2018 through September 2026. A row represents one month on a directional route. The reverse journey is excluded.

The [study extract](data/processed/tgv_cleaned.csv) contains **18 rows and 17 columns**. Each period includes one observation for each month from January through September. Matching months avoids comparing nine months of 2026 with a full year of 2025.

## 6. Project Structure

| Location | Contents |
|---|---|
| [data/raw/](data/raw/) | Archived source file used for the analysis |
| [data/processed/](data/processed/) | Validated route extract |
| [notebooks/](notebooks/) | Five ordered analysis steps |
| [outputs/tables/](outputs/tables/) | Period totals, rates and changes |
| [outputs/figures/](outputs/figures/) | Monthly comparisons and delay cause charts |

## 7. Methodology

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

## 8. Analysis and Evaluation

1. **Period comparison.** Calculate the 2026 value minus the 2025 value. Report rate differences in percentage points (pp).
2. **Monthly comparison.** Match each month across years to locate the largest gaps.
3. **Sensitivity check.** Remove February from both years and recompute punctuality from the remaining train counts.
4. **Delay diagnosis.** Compare the reported cause shares for February and June, the two highest cancellation months of 2026. For the period summary, give each month equal weight.

## 9. Results and Discussion

### Service reliability

| January–September | 2025 | 2026 | Change |
|---|---:|---:|---:|
| Scheduled trains | 5,629 | 5,473 | −156 |
| Cancelled trains | 45 | 105 | +60 |
| Operated trains | 5,584 | 5,368 | −216 |
| Arrival punctuality | 88.36% | 82.94% | −5.42 pp |
| Departure delay rate | 26.58% | 28.52% | +1.94 pp |
| Arrival delay rate | 11.64% | 17.06% | +5.42 pp |
| Average departure delay | 12.61 min | 15.08 min | +2.47 min |
| Average arrival delay | 44.81 min | 43.59 min | −1.23 min |
| Cancellation rate | 0.80% | 1.92% | +1.12 pp |

Changes use unrounded values. See the [exported KPI table](outputs/tables/kpi_summary.csv).

**Late arrivals became more frequent.** Despite 216 fewer operated trains, late arrivals rose from 650 to 916. Among trains arriving late, the average delay fell slightly. The drop in punctuality therefore reflects how often trains arrived late.

### February sensitivity check

| Months included | 2025 | 2026 | Gap |
|---|---:|---:|---:|
| January–September | 88.36% | 82.94% | −5.42 pp |
| Same months except February | 87.92% | 84.82% | −3.10 pp |

Excluding February narrows the gap by **2.32 points**. Punctuality was lower in 2026 in eight of the nine matched months. September was the exception, at 88.39% versus 82.14%.

### Reported delay causes

![Comparison of reported delay causes in February and June of both years](outputs/figures/critical_month_delay_causes.png)

In February 2026, external factors represented **81.82%** of reported delay causes. In June, station operations accounted for **53.56%**. These two months warrant separate investigations. The categories describe delays and cannot establish why trains were cancelled.

## 10. Installation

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

## 11. Usage

Start JupyterLab from the repository root with `python -m jupyterlab`. Open each notebook in the order below and choose **Run All**. The notebooks use paths relative to `notebooks/`.

| Notebook | Expected result |
|---|---|
| [01 · Data understanding](notebooks/01_data_understanding.ipynb) | Confirm the schema, route and month coverage |
| [02 · Data preparation](notebooks/02_data_preparation.ipynb) | Write 18 validated rows to `data/processed/tgv_cleaned.csv` |
| [03 · Performance analysis](notebooks/03_performance_analysis.ipynb) | Export seven indicators to `outputs/tables/kpi_summary.csv` |
| [04 · Monthly analysis](notebooks/04_monthly_performance_analysis.ipynb) | Generate five figures and compare both February scenarios |
| [05 · Delay diagnosis](notebooks/05_delay_diagnosis.ipynb) | Generate two figures comparing reported causes |

Use the included snapshot to reproduce the figures. A fresh export from SNCF may cover a different period or include revisions.

### Reproduce the published tables

Run `python tests/test_analysis.py` from the repository root. The test runs the Python cells of all five notebooks in order in a temporary workspace. It compares both CSV outputs with the published values and checks that all seven PNG files are generated. Your working files remain unchanged.

## 12. Challenges and Limitations

- Monthly aggregates cannot link a particular late departure to its arrival or identify a specific incident.
- A mean monthly cause share gives each month equal influence. It cannot be interpreted as the fraction of all delayed trains over nine months.
- The analysis covers one direction and two partial years. It cannot establish a network-wide trend.

## 13. Future Improvements

Compare the same nine months across earlier years to test how unusual February 2026 was. Where incident records are available, investigate the February and June disruptions separately.

## 14. Key Learnings

The denominator changes the operational question. Punctuality describes trains that ran, while the cancellation rate captures services passengers could never board. Reading both together shows why fewer operated trains and more late arrivals can occur in the same period.

## 15. References

- [SNCF Voyageurs — Régularité mensuelle TGV par liaisons](https://ressources.data.sncf.com/explore/dataset/regularite-mensuelle-tgv-aqst/)
- [Archived CSV](data/raw/tgv.csv) · [Validated extract](data/processed/tgv_cleaned.csv)

Data © SNCF Voyageurs · [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/)

## 16. Author

### Denos Kume

**MSc Control and Robotics**  
Data Science, Signal and Image Processing  
École Centrale de Nantes, France

[GitHub](https://github.com/denoskume) · [LinkedIn](https://www.linkedin.com/in/denoskume)

### License

The [MIT License](LICENSE) covers the original code by Denos Kume. It excludes other contributors’ work and third-party material. SNCF Voyageurs data and the derived database remain under [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/).
