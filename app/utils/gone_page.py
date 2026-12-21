from fastapi.responses import HTMLResponse

PAGE = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Link unavailable - LinkPulse</title>
  <style>
    body {{ margin: 0; min-height: 100vh; display: grid; place-items: center;
           background: #f8fafc; color: #0f172a; font-family: system-ui, sans-serif; }}
    main {{ margin: 16px; max-width: 420px; padding: 32px; text-align: center;
           background: #fff; border: 1px solid #e2e8f0; border-radius: 12px; }}
    p {{ color: #475569; }}
  </style>
</head>
<body>
  <main>
    <h1>Link unavailable</h1>
    <p>{message}</p>
    <p>Ask the person who shared it for a new link.</p>
  </main>
</body>
</html>
"""


def gone_page(message: str, headers: dict[str, str]) -> HTMLResponse:
    """HTTP 410 page. Only pass fixed messages here, never user input."""
    return HTMLResponse(PAGE.format(message=message), status_code=410, headers=headers)
