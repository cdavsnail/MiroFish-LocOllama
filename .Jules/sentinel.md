## 2024-05-18 - Path Traversal in Flask `send_file`
**Vulnerability:** User-controlled input (like report or simulation IDs) directly influenced the paths used in `send_file`, creating path traversal vulnerabilities allowing unauthorized file access.
**Learning:** Extracting directory bases via `os.path.dirname()` from tainted paths is security theater; it doesn't effectively mitigate the traversal because the directory resolution still involves the tainted input before validation.
**Prevention:** Always use Flask's `send_from_directory` with a fixed, trusted base directory and the untrusted filename dynamically provided as the second argument, rather than concatenating them and using `send_file`. `send_file` is still safe when the path is entirely server-generated (e.g. `tempfile.NamedTemporaryFile` paths).

## 2024-05-25 - XSS in Vue render functions
**Vulnerability:** Missing XSS sanitization when manually assigning user-controlled HTML to `innerHTML` via Vue`s `h()` render function.
**Learning:** `v-html` is not the only place where XSS can occur in Vue; manual `innerHTML` assignments in render functions are equally vulnerable and often overlooked.
**Prevention:** Always explicitly wrap any dynamically generated HTML content assigned to `innerHTML` with `DOMPurify.sanitize()`.
