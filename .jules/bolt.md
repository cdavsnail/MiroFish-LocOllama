## 2024-06-21 - [Avoid N+1 File I/O in local file architectures]
**Learning:** In local filesystem-based structures where file reading acts as a database lookup (like loading a project using `ProjectManager.get_project()`), looping over items and performing file reads creates a severe scalability bottleneck (N+1 reads issue).
**Action:** When querying lists or histories that share parent associations, always use local memoization dictionaries (e.g., `project_cache[project_id]`) to prevent redundant disk read operations and maintain performance.
