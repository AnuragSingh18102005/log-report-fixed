Read the Apache-style access log located at /app/access.log.

Generate a JSON report at /app/report.json.

The report must contain exactly these fields:

- total_requests: Total number of log entries.
- unique_ips: Number of unique client IP addresses.
- top_path: The HTTP request path that appears most frequently.

The output must be valid JSON and contain exactly those three fields.