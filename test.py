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
    
    "title":"patching practice"
    
}

patchres=requests.patch("https://jsonplaceholder.typicode.com/posts/1",json=data,timeout=5)
print(patchres.status_code)
print(patchres.json())

data={
    "body":"antha sodhi odhu"
}
patchres=requests.patch("https://jsonplaceholder.typicode.com/posts/1",json=data,timeout=5)
print(patchres.status_code)
print(patchres.json())

data={
    "title":"idhi kuda sodhi ekkuve"
}
patchres=requests.patch("https://jsonplaceholder.typicode.com/posts/1",json=data,timeout=5)
print(patchres.status_code)
print(patchres.json())
