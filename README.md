# NBA Player Statistics Analysis with NumPy

## Project Purpose
The purpose of this project is to utilize Python and the **NumPy** library to perform data analysis on real-world NBA player statistics. By converting raw data into Numpy `ndarrays`, we can efficiently calculate various performance metrics such as shooting accuracy, scoring efficiency, and defensive stats across thousands of player records.

## Class Design: `NBAPlayerAnalyzer`

The project is structured around a single class, `NBAPlayerAnalyzer`, designed to handle data loading, processing, and exporting.

### Attributes
- **`df` (DataFrame)**: Holds the raw data loaded from the TSV file using Pandas.
- **`player_names`, `seasons` (ndarrays)**: NumPy arrays storing player identifiers.
- **`fgm`, `fga`, `pts`, `blk`, etc. (ndarrays)**: Specific statistical columns converted to NumPy arrays for vectorized calculations.
- **`metrics` (Dictionary)**: Stores the calculated results (arrays) for each metric.

### Methods
1.  **`__init__(self, file_path)`**:
    - Loads the dataset.
    - Extracts relevant columns into NumPy arrays.
2.  **`safe_divide(self, a, b)`**:
    - A utility method to handle division. It uses `np.errstate` to ignore division-by-zero errors and replaces `NaN` or `Inf` values with 0.
3.  **`calculate_metrics(self)`**:
    - Performs the core analysis.
    - Calculates Accuracy (FGM/FGA), Efficiency (PTS/MIN), and Defensive stats (BLK/GP) using NumPy's element-wise operations.
4.  **`export_top_100(self, metric_name, filename)`**:
    - Sorts the calculated metric using `np.argsort`.
    - Extracts the top 100 players and corresponding seasons.
    - Saves the result to a CSV file.

## Limitations
- **Volume Thresholds**: The current analysis does not filter for a minimum number of games or attempts. A player with 1 attempt and 1 make (100%) may rank higher than a star player with high volume.
- **Data Quality**: The analysis assumes missing values (NaN) equate to zero performance in that category.

## How to Run
1. Ensure `NBA_Player_Stats.tsv` is in the directory.
2. Run the script:
   ```bash
   python main.py