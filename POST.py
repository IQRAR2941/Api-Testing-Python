import requests

url = "https://jsonplaceholder.typicode.com/posts"

headers = {"Content-Type": "application/json"}

body = {
    "title": "MY choice",
    "body": "abc",
    "userId": 1
}
# it returns the newly created object in form of dictionary....
try:
    response = requests.post(url=url, headers=headers, json=body, timeout=5)
    response.raise_for_status()

    if response.status_code == 201:
        print("Content added!")
        print("ID:", response.json()["id"])

except requests.exceptions.Timeout:
    print("Timed out!")
except requests.exceptions.ConnectionError:
    print("Connection error!")
except requests.exceptions.HTTPError:
    print("HTTP error!")
except requests.exceptions.RequestException as e:
    print("Request error:", e)
except Exception as e:
    print("Unexpected error:", e)