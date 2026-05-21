
## 2024-05-18 - [Optimize secondary user info queries in parallel simulation]
**Learning:** Found an N+1 query pattern in `backend/scripts/run_parallel_simulation.py` where a secondary query was executing for every processed action simply to fetch the `name` and `user_name` attributes of a user. The database query already had a `LEFT JOIN` on the user table, but the name/username columns were not included in the original `SELECT`.
**Action:** When enriching simulation actions or trace events, identify all related fields required from joined tables upfront. Include them in the initial `SELECT` projection using `LEFT JOIN`s, rather than querying them individually inside the enrichment loop later.
