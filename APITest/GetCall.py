import requests


def test_get_user():
    url = "https://jsonplaceholder.typicode.com/users/1"

    response = requests.get(url, timeout=10)

    # Validate status code
    print(response.status_code)
    assert response.status_code == 200

    # Convert response to JSON
    data = response.json()

    # Validate response fields
    if data["id"] == 1:

        assert data["id"] == 1
        assert data["name"] == "Leanne Graham"
        assert "email" in data
    else:
        assert data["id"] == 2
        assert data["name"] == "Ervin Howell"
        assert "email" in data

    print("GET API Test Passed")
    print(data)


test_get_user()

