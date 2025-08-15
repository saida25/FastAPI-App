import requests

response = requests.get("http://localhost:8000/items/5?q=query")
print(response.json())  # {'item_id': 5, 'q': 'query'}