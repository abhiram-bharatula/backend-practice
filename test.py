import requests

response= requests.get("https://jsonplaceholder.typicode.com/todos",params={"userId":1,"completed":"false"})
print("Status is :",response.status_code)
print("text it sent:\n",response.text)
print()
print(response.url)
print()

data=response.json()
print("json type:",type(data))
l=len(data)
for i in range(l):
    print(data[i]["title"])
    print(data[i]["completed"])
    print()


#print(f"to do, the user id is {data["userId"]}, and the title is {data["title"]}")


