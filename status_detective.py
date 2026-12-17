import requests

def describe_status(code):
    """Returns a human-readable description"""
    descriptions = {
        200: "OK — Request succeeded",
        201: "Created — New resource created successfully",
        204: "No Content — Success, but nothing to return",
        301: "Moved Permanently — Resource has a new URL",
        400: "Bad Request — Your request has an error",
        401: "Unauthorized — Authentication required",
        403: "Forbidden — You don't have permission",
        404: "Not Found — Resource doesn't exist",
        405: "Method Not Allowed — Wrong HTTP method for this resource",
        422: "Unprocessable Entity — Data validation failed",
        429: "Too Many Requests — Rate limit exceeded",
        500: "Internal Server Error — Server broke",
        502: "Bad Gateway — Upstream server error",
        503: "Service Unavailable — Server is down",
    }
    # Integer division groups HTTP status codes by their first digit (2xx, 4xx, 5xx)
    category = code // 100
    category_desc = {
        1: "informational",
        2: "Success",
        3: "Redirection",
        4: "Client Error",
        5: "Server Error",
    }

    category = category_desc.get(category)
    description = descriptions.get(code)
    return category, description

response = requests.get("https://jsonplaceholder.typicode.com/posts/1")
category, description = describe_status(response.status_code)
print("GET /posts/1")
print(f"    Status: {response.status_code} ({category})")
print(f"    Description: {description}")
print()


response = requests.get("https://jsonplaceholder.typicode.com/posts/99999")
category, description = describe_status(response.status_code)
print("GET /posts/99999")
print(f"    Status: {response.status_code} ({category})")
print(f"    Description: {description}")
print()


new_post = {
    "userId": 1,
    "title": "Testing Status Handling",
    "body": "Printing the status code, the status category and a short description for each api call."
}

response = requests.post("https://jsonplaceholder.typicode.com/posts", json=new_post)
category, description = describe_status(response.status_code)
print("POST /posts")
print(f"    Status: {response.status_code} ({category})")
print(f"    Description: {description}")
print()

response = requests.delete("https://jsonplaceholder.typicode.com/posts/1")
category, description = describe_status(response.status_code)
print("DELETE /posts/1")
print(f"    Status: {response.status_code} ({category})")
print(f"    Description: {description}")
print()


response = requests.get("https://jsonplaceholder.typicode.com/invalidendpoint")
category, description = describe_status(response.status_code)
print("GET /invalidendpoint")
print(f"    Status: {response.status_code} ({category})")
print(f"    Description: {description}")
print()


response = requests.get("https://jsonplaceholder.typicode.com/users/1/todos")
category, description = describe_status(response.status_code)
print("GET /users/1/todos")
print(f"    Status: {response.status_code} ({category})")
print(f"    Description: {description}")
print()

def api_call(method, url, **kwargs):
    """Makes an API call and returns a formatted status report"""

    # Dynamically selects the requests method (get, post, delete, etc.) based on the supplied method name
    request_method = getattr(requests, method)
    response = request_method(url, **kwargs)
    category, description = describe_status(response.status_code)

    return f"    Status: {response.status_code} ({category})\n\
    Description: {description}\n"
print("BONUS: GET /users/1/todos")
print(api_call("get", "https://jsonplaceholder.typicode.com/users/1/todos"))
