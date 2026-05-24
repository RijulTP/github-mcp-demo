from fastapi import FastAPI
from fastapi_mcp import FastApiMCP
import requests

app = FastAPI()


@app.get("/github/{username}")
def get_github_profile(username: str):
    response = requests.get(
        f"https://api.github.com/users/{username}"
    )

    if response.status_code != 200:
        return {"error": "User not found"}

    data = response.json()

    return {
        "username": data["login"],
        "followers": data["followers"],
        "public_repos": data["public_repos"],
        "profile_url": data["html_url"],
    }


mcp = FastApiMCP(
    app,
    name="GitHub MCP Server"
)

mcp.mount()