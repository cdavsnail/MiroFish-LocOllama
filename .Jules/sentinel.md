## 2024-05-18 - Path Traversal in Flask `send_file`
**Vulnerability:** User-controlled input (like report or simulation IDs) directly influenced the paths used in `send_file`, creating path traversal vulnerabilities allowing unauthorized file access.
**Learning:** Extracting directory bases via `os.path.dirname()` from tainted paths is security theater; it doesn't effectively mitigate the traversal because the directory resolution still involves the tainted input before validation.
**Prevention:** Always use Flask's `send_from_directory` with a fixed, trusted base directory and the untrusted filename dynamically provided as the second argument, rather than concatenating them and using `send_file`. `send_file` is still safe when the path is entirely server-generated (e.g. `tempfile.NamedTemporaryFile` paths).

## 2024-06-16 - XSS Vulnerability in Vue Render Functions
**Vulnerability:** User-controlled input (like agent answers) was directly rendered via `innerHTML` property inside Vue `h()` render functions without sanitization, creating Cross-Site Scripting (XSS) vulnerabilities.
**Learning:** Using Vue's `v-html` directive requires explicit sanitization, but manually setting the `innerHTML` DOM property in a custom render function (like `h('div', { innerHTML: userContent })`) also bypasses Vue's built-in escaping and requires explicit sanitization.
**Prevention:** Always use `DOMPurify.sanitize()` when setting raw HTML content in Vue render functions via `innerHTML` properties or `v-html` directives.
