## 2024-05-23 - Optimize simulation database queries
**Learning:** The simulation logger (`fetch_new_actions_from_db`) was querying the SQLite database for related content (users, posts, quotes, etc.) in a loop, resulting in a severe N+1 performance bottleneck.
**Action:** Replaced the loop with a single SQL query utilizing `LEFT JOIN` operations to fetch all related context information up front. Used `json_valid()` and `json_extract()` built-in SQLite functions inside the SQL to safely process the JSON strings directly in the DB engine, reducing Python overhead. Always use `CASE WHEN json_valid(column) THEN json_extract(column, ...) ELSE NULL END` when extracting from JSON strings to prevent errors from malformed data.

## 2024-05-27 - Optimize simulation API multiple disk reads
**Learning:** The `get_run_status_detail` API was previously calling `SimulationRunner.get_all_actions` 4 separate times to get `all_actions`, `twitter_actions`, `reddit_actions`, and `recent_actions`. Since `get_all_actions` parses large `.jsonl` files from disk line by line and converts them to Python objects each time, this caused O(4N) file I/O operations and JSON parsing overhead per API request.
**Action:** Replaced the 4 file parsing calls with a single `get_all_actions` call. Filtered the resulting in-memory Python objects to extract the subsets needed. When filtering subsets from a large list retrieved from disk or database, always read the data once and filter in memory using comprehensions, rather than requesting the same data block multiple times from the source.

## 2024-06-26 - Optimize simulation history report fetching
**Learning:** `get_simulation_history` iterated through simulations and called `_get_report_id_for_simulation` (scanning disk directories) and `ProjectManager.get_project` (reading file I/O) for each simulation. This resulted in O(N*M) disk scans and N+1 project reads, deteriorating performance as the number of reports/simulations scaled.
**Action:** When displaying lists that require reading scattered files across directories, extract file system scanning operations out of loops. Pre-fetch and cache file system data into in-memory dictionaries.
