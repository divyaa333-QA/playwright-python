import pytest
import time
from playwright.sync_api import Playwright
from jsonschema import validate

def test_api_request(playwright: Playwright):

    api_req = playwright.request.new_context()
    try:
       
       response = api_req.get("https://jsonplaceholder.typicode.com/posts/1")
       print("Response status code:", response.status)
       print("Response body:", response.json())

       assert response.status == 200

       data = response.json()
       assert data["id"] == 1
       assert data["userId"] == 1
       assert data["title"] != ""
       print("Post title:", data["title"])


    finally:
        api_req.dispose()


def test_api_post(playwright: Playwright):
    api_req = playwright.request.new_context()

    try:
        
        response = api_req.post("https://jsonplaceholder.typicode.com/posts", data = {"title": "Playwright API Testing",
            "body": "Learning API automation using Python",
            "userId": 1
        })

        data = response.json()
    
        assert response.status == 201
        assert data["title"] == "Playwright API Testing"
        assert data["body"] == "Learning API automation using Python"
        assert data["userId"] == 1
        assert "id" in data

        print("created post ID:", data["id"])

    finally:
        api_req.dispose()


def test_api_negative_post(playwright: Playwright):
    api_req = playwright.request.new_context()

    try:
        response = api_req.post(
            "https://jsonplaceholder.typicode.com/posts",
            data={
                "body": "Learning API automation using Python",
                "userId": 1
            }
        )

        print("Status Code:", response.status)
        print("Response Body:", response.json())

    finally:
        api_req.dispose()


def test_api_put(playwright: Playwright):

    api_req = playwright.request.new_context()
    try:
       
       response = api_req.put("https://jsonplaceholder.typicode.com/posts/1", data = {
    "id": 1,
    "title": "Updated Playwright API",
    "body": "Testing PUT request using Python",
    "userId": 1
})
       print("Response status code:", response.status)
       print("Response body:", response.json())

       assert response.status == 200

       data = response.json()
       
       assert data["title"] == "Updated Playwright API"    
       assert data["body"] == "Testing PUT request using Python"
   
       print("Post title:", data["title"])


    finally:
        api_req.dispose()


def test_api_delete(playwright: Playwright):

    api_req = playwright.request.new_context()
    try:
        response = api_req.delete(
            "https://jsonplaceholder.typicode.com/posts/1"
        )

        print("Response status:", response.status)

        assert response.status == 200

        print("Post deleted successfully!")

    finally:
        api_req.dispose()



def test_api_header(playwright: Playwright):
    api_req = playwright.request.new_context()

    try:
        response = api_req.get("https://jsonplaceholder.typicode.com/posts/1")
        print("Response status:", response.status)
        print("Response Body:", response.json())
        print("Response Headers:", response.headers)


        assert "application/json" in response.headers["content-type"]

    finally:
        api_req.dispose()

def test_api_response_time(playwright: Playwright):
    api_req = playwright.request.new_context()

    try:
         start_time = time.time()
         response = api_req.get("https://jsonplaceholder.typicode.com/posts/1")
         end_time = time.time()
         response_time = (end_time - start_time) * 1000
         print("Response time:", response_time, "ms")

         assert response_time < 2000
         assert response.status == 200

    finally:
        api_req.dispose()



from jsonschema import validate

def test_jsonschema(playwright: Playwright):
    api_req = playwright.request.new_context()

    try:
        response = api_req.get(
            "https://jsonplaceholder.typicode.com/posts/1"
        )

        assert response.status == 200

        data = response.json()

        schema = {
            "type": "object",
            "properties": {
                "userId": {"type": "integer"},
                "id": {"type": "integer"},
                "title": {"type": "string"},
                "body": {"type": "string"}
            },
            "required": ["userId", "id", "title", "body"]
        }

        validate(instance=data, schema=schema)

        print("Response Body:", data)
        print("JSON Schema validation passed!")

    finally:
        api_req.dispose()



