import phonenumbers
from phonenumbers import geocoder, carrier
a=input("Enter your 10 digit number:")
number = phonenumbers.parse("+91" + a)

location = geocoder.description_for_number(number, "en")
operator = carrier.name_for_number(number, "en")

print("Location:", location)
print("Carrier:", operator)


import requests

response = requests.get("http://ip-api.com/json/")
data = response.json()
print(data)
