import requests

response= requests.get("https://jsonplaceholder.typicode.com/todos/1")
print("Status is :",response.status_code)
print("text it sent:\n",response.text)
data=response.json()
print("json type:",type(data))
print(data["title"])
print(data["completed"])
print(f"to do, the user id is {data["userId"]}, and the title is {data["title"]}")


