## 2025-02-19 - Fix Path Traversal Vulnerability in File Downloads
**Vulnerability:** The Flask API endpoints (`/api/report/<id>/download`, `/api/simulation/config/download`, and `/api/simulation/script/<name>/download`) used the unsafe `send_file()` function to serve dynamically generated or user-requested files.
**Learning:** Using `send_file()` on user-controlled inputs or dynamically constructed paths without strict validation introduces Local File Inclusion (LFI) and Path Traversal risks.
**Prevention:** Always use `send_from_directory()` to securely serve files in Flask, ensuring that a trusted base directory is explicitly provided and never derived dynamically using `os.path.dirname(path)`.
