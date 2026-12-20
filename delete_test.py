import requests

delres=requests.delete("https://jsonplaceholder.typicode.com/posts/1",timeout=5)

print(delres.status_code)

print(delres.json())
