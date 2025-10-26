import requests

# The URL of your running server's 'predict' endpoint
url = 'http://127.0.0.1:5000/predict'

# The data you want to send for a prediction
# (This matches the features your model was trained on)
data = {
    'total_bill': 20.0,
    'size': 3
}

# Send the POST request with your data
response = requests.post(url, json=data)

# Print the prediction you get back from the server
print(response.json())