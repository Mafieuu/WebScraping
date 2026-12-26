# Calls the API. Start the server first, then run this in a second terminal.
import requests

BASE = "http://127.0.0.1:8000"


def show(r):
    """Print one line that sums up a response: method, path, status code and body."""
    print(r.request.method, r.url.replace(BASE, ""), "->", r.status_code, r.text)


show(requests.get(f"{BASE}/prices"))
show(requests.get(f"{BASE}/prices", params={"max_price": 800}))
show(requests.get(f"{BASE}/prices/rice"))
show(requests.get(f"{BASE}/prices/gold"))
show(requests.post(f"{BASE}/prices", json={"name": "milk", "price": 900}))
show(requests.put(f"{BASE}/prices/milk", json={"price": 950}))
show(requests.delete(f"{BASE}/prices/milk"))
show(requests.post(f"{BASE}/prices", json={"name": "salt", "price": "cheap"}))
