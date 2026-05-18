## 2024-05-18 - Fix N+1 Query in Simulation Data Enrichment
**Learning:** Enriching simulation data (e.g., in `run_parallel_simulation.py`) can cause N+1 query patterns when secondary queries are made in a loop to fetch related user/author info.
**Action:** Use SQL JOINs to fetch all required related information in the primary query to avoid N+1 query patterns and improve performance.
