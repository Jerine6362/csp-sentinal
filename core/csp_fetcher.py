import requests

def fetch_headers(url):
    try:
        response = requests.get(url, timeout=10)
        return response.headers
    except Exception as e:
        return {"error": str(e)}
