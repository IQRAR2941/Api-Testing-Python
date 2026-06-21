
import  requests 


def get_users():
    try:
         headers = {
        "Accept" : "application/json"}
         response = requests.get("https://jsonplaceholder.typicode.com/users" , timeout=5 , headers  = headers)
         if response.status_code==200 :
             print("Status code : ", response.status_code , " ok!")
             print("USER INFO - ")
             print("No of users : ", len(response.json()))
             for i in response.json():
                 print(i["name"] ," : ", i["email"])
             print(response.elapsed.total_seconds())
   
  
    except requests.exceptions.Timeout:
        print("Time out ")
    except requests.exceptions.ConnectionError:
        print("Unable to connect")
    except requests.exceptions.RequestException as e:
        print(f"Error : {e}")
    except Exception as e :
        print("Error : " ,e)
get_users()
