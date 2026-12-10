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
    "id":1,
    "title":"i changed the title",
    "userId":100,
    "body":"enduku niku"
}

putres=requests.put("https://jsonplaceholder.typicode.com/posts/1",json=data,timeout=5)
print(f"the code is {putres.status_code}")
print(putres.json())
