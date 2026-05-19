# Sentinel Security Journal

## 2026-05-19 - Path Traversal in Flask `send_file`
**Vulnerability:** Use of `flask.send_file` with dynamic or concatenated user inputs allows path traversal attacks.
**Learning:** Even when extracting the directory path from a user-provided file path, passing it as the base directory argument to `send_from_directory` is an anti-pattern and mere security theater, as it still trusts the user's traversal sequence.
**Prevention:** The `directory` argument for `send_from_directory` must always be a hardcoded, trusted base path, and the dynamic user input must be passed exclusively as the `path` argument. For temporary files, explicitly use `tempfile.gettempdir()` as the trusted base directory.
