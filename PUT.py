
import requests

def update_post() :
    url = "https://jsonplaceholder.typicode.com/posts/4"
    body = {
        "title" : "new post",
        "body" : "new body ",
        "userId" :4
    }
    try:
        response = requests.put(url = url , json = body , timeout=6)
        response.raise_for_status()
        if response.status_code==200:
            print("Updated ! ")
            print(response.json())
    except requests.exceptions.Timeout:
        print("Timeout ! ")
    except requests.exceptions.ConnectionError:
        print("Unable to connect / Server is not repsponding !")
    except requests.exceptions.HTTPError:
        print("HTTP ERROR ! ")
    except requests.exceptions.RequestException as e :
        print("error ...")
    except Exception as e :
        print("Unknown error ! ")

update_post()