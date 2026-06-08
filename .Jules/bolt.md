## 2024-05-23 - Optimize simulation database queries
**Learning:** The simulation logger (`fetch_new_actions_from_db`) was querying the SQLite database for related content (users, posts, quotes, etc.) in a loop, resulting in a severe N+1 performance bottleneck.
**Action:** Replaced the loop with a single SQL query utilizing `LEFT JOIN` operations to fetch all related context information up front. Used `json_valid()` and `json_extract()` built-in SQLite functions inside the SQL to safely process the JSON strings directly in the DB engine, reducing Python overhead. Always use `CASE WHEN json_valid(column) THEN json_extract(column, ...) ELSE NULL END` when extracting from JSON strings to prevent errors from malformed data.

## 2024-05-27 - Optimize simulation API multiple disk reads
**Learning:** The `get_run_status_detail` API was previously calling `SimulationRunner.get_all_actions` 4 separate times to get `all_actions`, `twitter_actions`, `reddit_actions`, and `recent_actions`. Since `get_all_actions` parses large `.jsonl` files from disk line by line and converts them to Python objects each time, this caused O(4N) file I/O operations and JSON parsing overhead per API request.
**Action:** Replaced the 4 file parsing calls with a single `get_all_actions` call. Filtered the resulting in-memory Python objects to extract the subsets needed. When filtering subsets from a large list retrieved from disk or database, always read the data once and filter in memory using comprehensions, rather than requesting the same data block multiple times from the source.
## 2024-05-24 - Pre-load and cache related data in simulations

**Learning:** When retrieving a list of objects (like simulations) and enhancing them with related data from the filesystem (like fetching projects or reports per simulation), calling file I/O operations inside a loop causes an N+1 query problem, which severely impacts performance as N grows.
**Action:** When retrieving related data from the filesystem for a collection, read the related files outside the loop once, pre-load them into dictionaries (hash maps), and use O(1) lookups during the iteration to avoid N+1 file I/O overhead.
