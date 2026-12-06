# Test report

## Execution result: PASS

The complete analytical notebook was executed in a fresh Python kernel using `nbclient.NotebookClient(..., timeout=180, kernel_name="python3")`, from the project directory, with the bundled data. All 27 code cells completed; no error outputs were present. The saved notebook contains execution counts and outputs. The assertions in the last cell passed. Test scope covers Python execution and file generation, not every possible browser or operating system.

- 72 total notebook cells; 27 executable code cells.
- 31 embedded static figure outputs; 31 static PNG files.
- 26 charts in the standalone dashboard; 10 conventional choropleth HTML files; executive findings generated in Markdown and embedded in the dashboard.
- 23,580 retained simulated US records; 4,596 international records; 20 selected episode windows, 16 in non-overlap sensitivity subset.
- Notebook schema validated with nbformat. Bundled input inventory checked: 18 raw CSVs, state lookup and geographic reference.

## Tested environment

Python 3.13.5 (Linux). Direct package versions:

- numpy: 2.3.5
- pandas: 2.2.3
- matplotlib: 3.10.8
- seaborn: 0.13.2
- scipy: 1.17.0
- plotly: 6.5.2
- ipykernel: 7.2.0
- jupyterlab: 4.5.3
- nbformat: 5.10.4
- nbclient: 0.10.4
- nbconvert: 7.17.1

## Validation coverage

- Damage parser: unit multiplier, zero and unknown behavior.
- Exact duplicate and key checks; valid state mapping and timestamps; row-count reconciliation.
- Population key uniqueness and positivity; unknown severity consistency.
- Grouped calendar counts and resampling equality; pivot and unstack count equality; totals and coverage reconcile.
- Price data: unique sorted dates, positive values and consistent OHLC range.
- Full event windows, nonmissing returns, exactly zero SPY-relative daily return.
- Dashboard and expected outputs generated, including the executive summary.

During development, explicit colors fixed compatibility problems between the installed Matplotlib and Seaborn versions. Clustering was corrected to distinguish no recorded category events (zero observed subtotal) from reported events with missing losses (unknown). The revised, single-notebook project also passed a fresh-kernel run after the narrative, interpretation, and executive-summary updates.

## Known limitations

All input numerical/event data is synthetic; no live data download or real-data migration was executed. Natural Earth outlines are coarse. Conventional geographic Plotly HTML may require network topology assets; the main dashboard uses offline tile/polygon maps. The standalone HTML was generated and its existence and size checked; it was not interactively tested in every browser. Some library warnings about deprecated or singular plot behavior may appear; they are not execution failures. Installation on other systems was not tested.
