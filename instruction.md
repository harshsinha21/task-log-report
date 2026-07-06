An Apache-style access log is waiting for you at /app/access.log. Parse it and write a
JSON summary report to /app/report.json.

The report must be a single JSON object with exactly these three keys:

- `total_requests` (integer): the total number of requests in the log — one request per non-empty line.
- `unique_ips` (integer): the number of distinct client IP addresses. The client IP is the first whitespace-separated field on each line.
- `top_path` (string): the request path that was requested most often. The request path is the path portion of the quoted request line (for example, the `/page.html` in `"GET /page.html HTTP/1.1"`).

Success criteria:

1. /app/report.json exists and contains a single valid JSON object.
2. `total_requests` equals the number of requests in the log.
3. `unique_ips` equals the number of distinct client IP addresses.
4. `top_path` equals the most frequently requested path.
