## 2025-05-21 - Fix Path Traversal in File Downloads
**Vulnerability:** The application used Flask's `send_file` directly with user-provided IDs (`report_id`, `simulation_id`) embedded in the path for downloading reports, configs, and scripts.
**Learning:** `send_file` does not automatically sandbox paths, making it vulnerable to path traversal if the input contains `../`. `send_from_directory` properly sandboxes the request to a specific directory.
**Prevention:** Always use `send_from_directory(directory, path)` for serving files where the `path` or part of the `path` comes from user input. Temporary files generated on the server with secure random names can still safely use `send_file`.
