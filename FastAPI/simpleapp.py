import requests, time, json
URL = "https://api.restful-api.dev/objects"
print("")
print(f"You are using URL is: {URL}")
print("")
time.sleep(1)
response = requests.get(URL)
print(f"URL response code is: {response.status_code}")
time.sleep(2)
if response.status_code == 200:
    print("")
    data = response.json()
    print(json.dumps(data, indent=2))
else:
    print(f"Error: {response_status_code}")
