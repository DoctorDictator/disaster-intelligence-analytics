# Disaster Intelligence Analytics

**End-to-end Python analytics project | Economic losses, geography and insurance-market response | 2015–2023**

> **Synthetic-data disclosure:** All event records, loss values, population estimates, casualties, prices and volumes are fictional. Geographic outlines are Natural Earth reference data. The generator introduces seasonal patterns and insurer shocks. Results describe the simulation, not historical facts.

## 1. Project overview

The project integrates nine annual storm files, an international disaster table, population denominators and seven OHLCV price series to investigate event frequency, loss concentration, geographical exposure and simulated insurance-market response. One fully implemented notebook generates a data-quality audit, static visualizations, analytical tables and an interactive dashboard. It uses Python, NumPy, Pandas, Matplotlib, Seaborn and Plotly, without machine learning.

### Executive results (bundled simulation)

- 23,580 retained US event reports and 4,596 international records.
- $44.38 billion in complete-record loss subtotals; 90.67% complete damage coverage.
- Thunderstorms lead counts, hurricanes lead known loss, and the upper 1% loss tail accounts for 63.91% of known damage.
- California leads raw counts; Alabama leads normalized reporting rates.
- 20 major episode windows, with 16 in the non-overlap sensitivity subset.

These outputs are recomputed by the notebook. See `outputs/dashboard.html` or `outputs/executive_summary.md` for results.

## 2. Quick start (recommended)

Extract the ZIP into a normal writable directory. Open a terminal **inside `Disaster_Intelligence_Analytics`**, not the ZIP. Python 3.13 is recommended; the tested environment is listed in `TEST_REPORT.md`.

```bash
python -m venv .venv
```

Activate the environment:

```bash
# Linux/macOS
source .venv/bin/activate
```

```powershell
# Windows PowerShell
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, you can run `.venv\Scripts\python.exe -m pip ...` and `.venv\Scripts\python.exe -m jupyter lab` directly instead. On some systems use `python3` or `py -3` instead of `python` when creating the environment.

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m jupyter lab
```

1. Open `Disaster_Intelligence_Analytics.ipynb`.
2. Select the Python 3 kernel from your environment.
3. Choose **Kernel > Restart Kernel and Run All Cells**. All input CSVs are bundled; you do not need an API key, Yahoo Finance account, or download script. Installing dependencies the first time requires network access unless wheels are already available.
4. Read each Markdown explanation before its code. Inspect the tables and figures as they appear.
5. After the last cell, open `outputs/dashboard.html` in a browser. This report includes all offline-compatible interactive plots and embeds Plotly.js. The static PNGs and CSVs are in `outputs/`. The separate `geo_*.html` conventional choropleths may require internet for Plotly topology. The main dashboard's US tile and world polygon maps avoid that requirement.

If the frontend does not display Plotly MIME charts, open `outputs/dashboard.html`; it is the reliable offline visualization route. In a classic notebook, you can alternatively set `pio.renderers.default = 'notebook'` after the setup cell. The supplied notebook was executed with a Python kernel; not every browser/frontend combination has been visually tested.

### Headless run (optional)

```bash
python -m jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=180 --output executed_analysis.ipynb Disaster_Intelligence_Analytics.ipynb
```

This executes a fresh copy; the outputs directory is regenerated. Allow each cell to complete, especially KDE grids and Plotly figures. 

## 3. Repository structure

```text
Disaster_Intelligence_Analytics/
├── Disaster_Intelligence_Analytics.ipynb  # complete executed analysis
├── README.md                            # setup, methodology and results
├── DATA_DICTIONARY.md                   # fields, provenance and assumptions
├── TEST_REPORT.md                       # execution checks and known limitations
├── requirements.txt                     # tested package versions
├── .gitignore                           # virtual environments, caches, generated output
├── scripts/
│   └── generate_demo_data.py            # deterministic synthetic data generator
├── data/
│   ├── raw/
│   │   ├── storm_events_2015.csv ... storm_events_2023.csv
│   │   ├── global_disasters.csv
│   │   ├── state_population.csv
│   │   └── prices_ALL.csv ... prices_SPY.csv
│   └── reference/
│       ├── states.csv
│       └── world_boundaries.geojson
└── outputs/                            # regenerated figures, tables and dashboard
```

The archive includes generated results as a convenience. `.gitignore` keeps the `outputs/` directory out of future commits to avoid binary clutter; the input CSVs remain tracked. If you want a portfolio release, publish the HTML dashboard separately or explicitly add selected small assets. No real-world datasets, account credentials, or course subtitle text are redistributed here.

## 4. Dataset inventory

| Input | Grain | Analysis role |
|---|---|---|
| Nine storm files | Event report, possibly duplicated | Cleaning, episodes, time and state aggregation |
| International disasters | One synthetic disaster ID | Separate country-level map and global patterns |
| State population | State/year | Denominator for events per 100,000 person-years and loss per person-year |
| Seven OHLCV files | Ticker/session | Hierarchical financial data, returns, volatility, event alignment |
| State reference | Postal code | Standardizing names and geography |
| World GeoJSON | Natural Earth country geometry | Offline country polygons |

All synthetic records are produced by `scripts/generate_demo_data.py` using NumPy RNG seed 42. It intentionally creates exact duplicate rows, missing and malformed losses, negative or invalid durations, inconsistent case/whitespace, variable episode sizes and simulated nontrading dates. The source calendar is not an official exchange calendar. The script is optional; the CSVs are already included.

To regenerate the bundled CSVs (overwrites synthetic CSVs):

```bash
python scripts/generate_demo_data.py
```

The geographic reference is not generated by that script. See `DATA_DICTIONARY.md` for the source and license. No network is used by the generator.

## 5. Analytical pipeline and technical coverage

| Component | Analytical focus | Core functions and ideas |
|---|---|---|
| 1. Acquisition | Can I understand the raw tables? | `Path`, `glob`, `read_csv`, list comprehension, `concat`, `head`, `info`, `describe`, `nunique` |
| 2. Cleaning | Can I trust each field? | regex, dictionaries, `apply`, `map`, string methods, `isna`, `drop_duplicates`, `to_datetime`, masks, assertions |
| 3. Features | How do I create meaningful dimensions? | `.dt`, lambda, `np.where`, `pd.cut`, `log1p`, `merge(validate=...)`, explicit missing values |
| 4. EDA | Which categories and locations dominate? | `groupby`, `agg`, `size`, `count`, `mean`, `median`, `std`, `quantile`, `value_counts`, `idxmax`, `nlargest` |
| 5. Distribution | What is the shape of damage? | histogram, bins, Gaussian KDE, bandwidth, rug, joint scatter/hex/reg/KDE, pairplot, log transform |
| 6. Categories | Do counts and losses tell different stories? | countplot, mean/median/SD barplot, box/violin, split, strip/jitter, swarm/overlay, catplot |
| 7. Time | What changes over time? | `groupby`, `resample`, `reindex`, `rolling`, `pct_change`, line, area, stacked bar, hist, scatter color/size, box, hexbin, KDE |
| 8. Matrices | Which states have similar profiles? | `pivot_table`, `unstack`, `corr`, heatmap, annotations, dendrogram, clustermap, min-max scaling |
| 9. Grids | How do relationships vary across subsets? | PairGrid map methods, FacetGrid, lmplot, hue, row/col, markers, aspect, context, palette, despine |
| 10. Geography | Do rankings change after adjusting population? | state codes, ISO-3, choropleth data/layout dictionaries, color bars, hover, geographic projection, offline tiles/polygons |
| 11. Finance | How do returns vary around major episodes? | `MultiIndex`, `xs`, `pct_change`, `idxmin`, `idxmax`, returns, rolling SD/MA, correlation, candlestick, Bollinger, `searchsorted`, window sensitivity |
| 12. Report | How do I communicate reproducibly? | Plotly Express / Graph Objects, scatter, bars, histograms, box, bubble, spread, scatter matrix, stacked area, 3D surface, HTML export, tests |

### Legacy course syntax

| Course API | Used in this project | Why |
|---|---|---|
| `sns.distplot` | `sns.histplot(..., kde=True)` and `sns.kdeplot` | deprecated distribution helper |
| `sns.factorplot` | `sns.catplot` | modern categorical figure-level API |
| `size=` for figure grids | `height=` | modern Seaborn parameter |
| Cufflinks `df.iplot` | `px` and `go` | modern offline interactive Plotly charts |
| `df.ix` | `.loc` / `.iloc` | removed ambiguous indexer |
| `df.corr()` across mixed columns | select explicit numeric columns | avoid object-column errors |

The focus is understanding methods rather than reproducing obsolete syntax. Installation is via pip rather than an old Anaconda environment. The project does not reimplement every trivial styling variant or every lecture's original exercise dataset; instead, it applies the substantive visualization and analytical techniques to one coherent problem.

## 6. Analytical methodology and guardrails

**Cleaning:** Parse damage values with K/M/B multipliers. Keep missing/invalid values as `NaN`. Drop exact duplicates, not arbitrary conflicting IDs. Validate unique state/year keys. Do not treat a blank loss as zero. Negative durations become unknown. Analyze events by start calendar year rather than annual file label.

**Damage:** `total_damage` exists only when both components are known. It is a complete-case reported loss, not total actual damage. `reported_subtotal` is retained for partial observations. Report coverage, counts and known totals together. Dollar figures are nominal simulated USD, not inflation adjusted. Severity thresholds are educational, not official classifications.

**Rates:** Aggregate per state/year, then divide by that year's population. For pooled years, divide summed event counts and known damage by summed annual population (person-years). This is a reporting rate, not individual risk.

**Time:** A complete generated date index permits zero recorded events on empty dates; missing damage on event dates is not zero. The rolling 30-day mean uses 30 daily observations. Month-over-month percentage changes with zero denominators are unknown.

**Statistics:** Histograms depend on bins. KDE depends on bandwidth and should be interpreted with the scale in mind. Box-plot outliers can be valid. Correlation is descriptive. A cluster depends on chosen variables and scaling. Linear fit lines do not prove causation. Samples use fixed seeds and are not weighted to represent population risk.

**Finance:** All stock values are simulated. Simple return is `(P_t/P_(t-1))-1`; cumulative return is the product of `1+r` minus one. Annualized volatility uses `sqrt(252)` as an approximation. Returns are computed on a price buffer before slicing 2015–2023. Adjusted close equals close only for these simulated series. Event day is the first session on or after the recorded date; intraday timing is not known. An episode is grouped before ranking; coverage is retained. Excess return is a simple subtraction of SPY, not a causal model. Compound window returns separately before subtracting. Exclude overlapping windows in a sensitivity test. The generator creates some market shocks, so apparent findings are built into the simulation.

**Geography:** The dashboard includes all-state tile maps and a country polygon map (coarse, offline longitude/latitude geometry). True Plotly choropleths are exported separately with state boundaries, world projection controls and color bars. Some conventional Plotly map renders may request network topology. Never combine the independent simulated global and US totals.

## 7. Generated outputs

| File | Purpose |
|---|---|
| `dashboard.html` | Interactive analytical report with computed findings |
| `executive_summary.md` / `findings.json` | Computed results, human-readable and machine-readable |
| `data_quality.csv` | Input counts, removals, missing losses and invalid durations |
| `state_year_summary.csv` | State/year totals and normalized reporting rates |
| `financial_summary.csv` | Returns, volatility, extreme dates and correlation |
| `event_windows.csv` | Episode × ticker × relative trading session |
| `event_window_summary.csv` | Compounded benchmark-relative returns, percentage points |
| `*.png` | Static statistical, time-series and financial plots |
| `geo_*.html` | Conventional projected choropleths |

The notebook explains analytical decisions and interprets calculated outputs. All files regenerate from bundled inputs. Compare counts, loss coverage and normalized rates as separate measures. The event-window sensitivity analysis does not establish causation.

## 8. Real-data migration (optional, not a turnkey feature)

Network downloads were unavailable during creation, so the included disaster, population and finance tables are **not** genuine historical records. To turn this into an empirical project, create a separate copy and replace the inputs after adapting the schemas; do not simply rename a file. Real datasets introduce timezone definitions, reporting changes, licensing, corporate actions, exchange calendars and coverage issues that the simulation does not solve.

- NOAA Storm Events: https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/ — obtain the yearly detail files and inspect their documentation. Map `EVENT_ID`, `EPISODE_ID`, `STATE`, `EVENT_TYPE`, start/end timestamps, `DAMAGE_PROPERTY`, `DAMAGE_CROPS` and casualty columns to the simulation schema. Handle NOAA date formats, event timezone and event-type taxonomy explicitly.
- EM-DAT: https://public.emdat.be/ — register if required, review the terms and field definitions. Normalize ISO codes, disaster identifiers, years, damage units (some fields are expressed in thousands), and the meaning of affected people. Do not assume all loss fields use the same unit.
- US Census: https://www.census.gov/programs-surveys/popest.html — select consistent annual state population vintages and reconcile 2020 overlaps, then reshape to `state_code`, `year`, `population`.
- Historical OHLCV: https://finance.yahoo.com/ — obtain permitted historical data from a suitable provider for ALL, TRV, PGR, CB, AFL, HIG and SPY. Use genuine split/dividend adjustment conventions and actual trading calendars. Validate all dates and missing prices; account for trading days and market close timestamps in event alignment.
- Natural Earth: https://www.naturalearthdata.com/about/terms-of-use/ — public-domain geographic data used for reference outlines.

Adapt `DATA_DICTIONARY.md`, revise all synthetic labels and the analysis window, write new schema tests, and reassess the event study design. Do not claim the simulation conclusions as real findings. Source licenses and access rules may change; verify them before distributing real data. These links are supplied as starting points, not live-verified downloads from this environment.

## 9. Git and troubleshooting

```bash
git init
git add .
git commit -m "Add disaster intelligence analytics"
```

`git status --ignored` will show the ignored generated output and virtual environment. Do not commit API keys, private data or `.env` files. The raw synthetic data is intentionally not ignored.

| Symptom | Action |
|---|---|
| `ModuleNotFoundError` | Activate the environment and install requirements; confirm the selected kernel uses that Python. |
| `FileNotFoundError` | Extract the whole ZIP and launch Jupyter in the project directory. |
| Blank Plotly chart | Open the generated dashboard HTML or change renderer as noted above. |
| Conventional choropleth blank offline | Use the offline tile/polygon maps in the dashboard; conventional geo may need topology resources. |
| Assertion failure | Read the message and investigate the schema/data; do not remove assertions blindly. Restore the bundled CSVs if changed. |
| Running cells out of order | Restart kernel and run all cells. |

## 10. Limitations and reproducibility

This is a simulation-based analytics project, not an empirical research product. Values and relationships were generated deliberately; the data cannot substantiate claims about real disasters, casualties, insurance stocks or markets. Real reporting coverage, geographic differences, inflation, corporate actions, calendar details and statistical inference require separate work. The map boundaries are coarse and not authoritative. The real-source migration is documented, not execution tested. The notebook was tested using the bundled files and package versions in `TEST_REPORT.md`. Browser behavior depends on frontend and browser. The complete notebook regenerates all analytical outputs.
