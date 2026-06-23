import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

try:
    response = requests.delete(url, timeout=5)
    response.raise_for_status()

    if response.status_code in [200, 204]:
        print("Deleted successfully!")
        if response.status_code == 200:
            print(response.json())  # only if 200, not 204

except requests.exceptions.Timeout:
    print("Timed out")
except requests.exceptions.ConnectionError:
    print("Connection failed")
except requests.exceptions.HTTPError as e:
    print(f"HTTP error: {e}")
except requests.exceptions.RequestException as e:
    print(f"Request error: {e}")
except Exception as e:
    print(f"Unexpected: {e}")