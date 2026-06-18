## 2024-05-18 - Path Traversal in Flask `send_file`
**Vulnerability:** User-controlled input (like report or simulation IDs) directly influenced the paths used in `send_file`, creating path traversal vulnerabilities allowing unauthorized file access.
**Learning:** Extracting directory bases via `os.path.dirname()` from tainted paths is security theater; it doesn't effectively mitigate the traversal because the directory resolution still involves the tainted input before validation.
**Prevention:** Always use Flask's `send_from_directory` with a fixed, trusted base directory and the untrusted filename dynamically provided as the second argument, rather than concatenating them and using `send_file`. `send_file` is still safe when the path is entirely server-generated (e.g. `tempfile.NamedTemporaryFile` paths).
## 2026-06-18 - Prevent XSS in Vue Programmatic `innerHTML` assignments
**Vulnerability:** XSS vulnerability where user input (`answerText`) was assigned directly to `innerHTML` inside a Vue programmatic `h()` render function.
**Learning:** The built-in frontend Security Standard requiring `DOMPurify.sanitize()` on `v-html` bindings must also be explicitly applied to any manual programmatic assignment of `innerHTML` using the `h()` render function, as these assignments bypass template parsing and default sanitization mechanisms.
**Prevention:** When using programmatic `h()` render functions in Vue, ensure any `innerHTML` attribute receiving dynamic user input is explicitly wrapped in `DOMPurify.sanitize()`.
