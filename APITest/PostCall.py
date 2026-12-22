import requests

import requests

def test_create_post():

    url = "https://jsonplaceholder.typicode.com/posts"

    payload = {
        "title": "API Testing",
        "body": "Learning POST API using Python",
        "userId": 1
    }

    headers = {
        "Content-Type": "application/json"
    }

    response = requests.post(
        url,
        json=payload,
        headers=headers,
        timeout=10
    )

    # Validate status code
    assert response.status_code == 201
    print(response.status_code)
    # Convert response to JSON
    data = response.json()

    # Validate response
    assert data["title"] == payload["title"]
    assert data["body"] == payload["body"]
    assert data["userId"] == 1
    assert "id" in data

    print("POST API Test Passed")
    print(data)

test_create_post()