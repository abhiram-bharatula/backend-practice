import requests

"""response= requests.get("https://jsonplaceholder.typicode.com/todos",params={"userId":1,"completed":"false"})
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

"""
#print(f"to do, the user id is {data["userId"]}, and the title is {data["title"]}")
data={
    "title":"this is my post 1",
    "att2":123
}
postres=requests.post("https://jsonplaceholder.typicode.com/posts",json=data,timeout=5)

print(postres.status_code)
print(postres.json)
