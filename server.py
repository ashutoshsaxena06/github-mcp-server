#!/usr/bin/env python3
"""
MCP Server for GitHub Integration
Provides tools and resources for interacting with GitHub repositories, issues, PRs, and more.
"""

import os
from typing import Optional
from mcp.server import Server
from mcp.types import Tool, TextContent, CallToolResult, Resource, ResourceTemplate
import mcp.types as types
from github import Github, GithubException
from dotenv import load_dotenv


# Load environment variables
load_dotenv()

# Initialize MCP Server
server = Server("github-mcp-server")

# GitHub client initialization
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
if not GITHUB_TOKEN:
    raise ValueError("GITHUB_TOKEN environment variable not set")

github_client = Github(GITHUB_TOKEN)


# ==================== RESOURCES ====================

@server.list_resources()
async def handle_list_resources() -> list[types.Resource]:
    """List available GitHub resources"""
    return [
        Resource(
            uri="github://repos",
            name="GitHub Repositories",
            description="List user repositories",
            mimeType="application/json",
        ),
        Resource(
            uri="github://user",
            name="GitHub User Profile",
            description="Get authenticated user profile information",
            mimeType="application/json",
        ),
    ]


@server.read_resource()
async def handle_read_resource(uri: str) -> str:
    """Read resource content"""
    try:
        if uri == "github://repos":
            user = github_client.get_user()
            repos = user.get_repos()
            repos_data = []
            for repo in repos[:10]:  # Limit to 10 repos
                repos_data.append({
                    "name": repo.name,
                    "url": repo.html_url,
                    "description": repo.description,
                    "language": repo.language,
                    "stars": repo.stargazers_count,
                })
            return str(repos_data)

        elif uri == "github://user":
            user = github_client.get_user()
            user_data = {
                "login": user.login,
                "name": user.name,
                "bio": user.bio,
                "email": user.email,
                "location": user.location,
                "public_repos": user.public_repos,
                "followers": user.followers,
                "following": user.following,
            }
            return str(user_data)

        else:
            return f"Unknown resource: {uri}"

    except GithubException as e:
        return f"GitHub API Error: {e.data.get('message', str(e))}"


# ==================== TOOLS ====================

@server.list_tools()
async def handle_list_tools() -> list[types.Tool]:
    """List available GitHub tools"""
    return [
        Tool(
            name="get_repository",
            description="Get repository information by owner and name",
            inputSchema={
                "type": "object",
                "properties": {
                    "owner": {"type": "string", "description": "Repository owner"},
                    "repo": {"type": "string", "description": "Repository name"},
                },
                "required": ["owner", "repo"],
            },
        ),
        Tool(
            name="list_issues",
            description="List issues in a repository",
            inputSchema={
                "type": "object",
                "properties": {
                    "owner": {"type": "string", "description": "Repository owner"},
                    "repo": {"type": "string", "description": "Repository name"},
                    "state": {
                        "type": "string",
                        "enum": ["open", "closed", "all"],
                        "description": "Issue state",
                    },
                    "limit": {"type": "integer", "description": "Number of issues to return (default 10)"},
                },
                "required": ["owner", "repo"],
            },
        ),
        Tool(
            name="create_issue",
            description="Create a new issue in a repository",
            inputSchema={
                "type": "object",
                "properties": {
                    "owner": {"type": "string", "description": "Repository owner"},
                    "repo": {"type": "string", "description": "Repository name"},
                    "title": {"type": "string", "description": "Issue title"},
                    "body": {"type": "string", "description": "Issue description"},
                    "labels": {"type": "array", "items": {"type": "string"}, "description": "Labels for the issue"},
                },
                "required": ["owner", "repo", "title"],
            },
        ),
        Tool(
            name="list_pull_requests",
            description="List pull requests in a repository",
            inputSchema={
                "type": "object",
                "properties": {
                    "owner": {"type": "string", "description": "Repository owner"},
                    "repo": {"type": "string", "description": "Repository name"},
                    "state": {
                        "type": "string",
                        "enum": ["open", "closed", "all"],
                        "description": "PR state",
                    },
                    "limit": {"type": "integer", "description": "Number of PRs to return (default 10)"},
                },
                "required": ["owner", "repo"],
            },
        ),
        Tool(
            name="get_file_content",
            description="Get content of a file from a repository",
            inputSchema={
                "type": "object",
                "properties": {
                    "owner": {"type": "string", "description": "Repository owner"},
                    "repo": {"type": "string", "description": "Repository name"},
                    "path": {"type": "string", "description": "File path in repository"},
                    "ref": {"type": "string", "description": "Git ref (branch/tag/commit, default: main)"},
                },
                "required": ["owner", "repo", "path"],
            },
        ),
        Tool(
            name="search_repositories",
            description="Search for repositories on GitHub",
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "Search query"},
                    "limit": {"type": "integer", "description": "Number of results (default 10)"},
                },
                "required": ["query"],
            },
        ),
        Tool(
            name="list_branches",
            description="List branches in a repository",
            inputSchema={
                "type": "object",
                "properties": {
                    "owner": {"type": "string", "description": "Repository owner"},
                    "repo": {"type": "string", "description": "Repository name"},
                },
                "required": ["owner", "repo"],
            },
        ),
        Tool(
            name="get_user_info",
            description="Get information about a GitHub user",
            inputSchema={
                "type": "object",
                "properties": {
                    "username": {"type": "string", "description": "GitHub username"},
                },
                "required": ["username"],
            },
        ),
    ]


@server.call_tool()
async def handle_call_tool(name: str, arguments: dict) -> list[types.TextContent]:
    """Handle tool calls"""
    try:
        if name == "get_repository":
            owner = arguments["owner"]
            repo_name = arguments["repo"]
            repo = github_client.get_user(owner).get_repo(repo_name)

            result = {
                "name": repo.name,
                "full_name": repo.full_name,
                "description": repo.description,
                "url": repo.html_url,
                "clone_url": repo.clone_url,
                "language": repo.language,
                "stars": repo.stargazers_count,
                "forks": repo.forks_count,
                "open_issues": repo.open_issues_count,
                "created_at": str(repo.created_at),
                "updated_at": str(repo.updated_at),
            }
            return [TextContent(type="text", text=str(result))]

        elif name == "list_issues":
            owner = arguments["owner"]
            repo_name = arguments["repo"]
            state = arguments.get("state", "open")
            limit = arguments.get("limit", 10)

            repo = github_client.get_user(owner).get_repo(repo_name)
            issues = repo.get_issues(state=state)

            issues_list = []
            for i, issue in enumerate(issues):
                if i >= limit:
                    break
                issues_list.append({
                    "number": issue.number,
                    "title": issue.title,
                    "state": issue.state,
                    "url": issue.html_url,
                    "created_at": str(issue.created_at),
                    "updated_at": str(issue.updated_at),
                })

            return [TextContent(type="text", text=str(issues_list))]

        elif name == "create_issue":
            owner = arguments["owner"]
            repo_name = arguments["repo"]
            title = arguments["title"]
            body = arguments.get("body", "")
            labels = arguments.get("labels", [])

            repo = github_client.get_user(owner).get_repo(repo_name)
            issue = repo.create_issue(title=title, body=body, labels=labels)

            result = {
                "number": issue.number,
                "title": issue.title,
                "url": issue.html_url,
                "state": issue.state,
            }
            return [TextContent(type="text", text=f"Issue created: {str(result)}")]

        elif name == "list_pull_requests":
            owner = arguments["owner"]
            repo_name = arguments["repo"]
            state = arguments.get("state", "open")
            limit = arguments.get("limit", 10)

            repo = github_client.get_user(owner).get_repo(repo_name)
            pulls = repo.get_pulls(state=state)

            prs_list = []
            for i, pr in enumerate(pulls):
                if i >= limit:
                    break
                prs_list.append({
                    "number": pr.number,
                    "title": pr.title,
                    "state": pr.state,
                    "url": pr.html_url,
                    "created_at": str(pr.created_at),
                    "updated_at": str(pr.updated_at),
                })

            return [TextContent(type="text", text=str(prs_list))]

        elif name == "get_file_content":
            owner = arguments["owner"]
            repo_name = arguments["repo"]
            path = arguments["path"]
            ref = arguments.get("ref", "main")

            repo = github_client.get_user(owner).get_repo(repo_name)
            file_content = repo.get_contents(path, ref=ref)

            return [TextContent(type="text", text=file_content.decoded_content.decode("utf-8"))]

        elif name == "search_repositories":
            query = arguments["query"]
            limit = arguments.get("limit", 10)

            repos = github_client.search_repositories(query=query)

            results = []
            for i, repo in enumerate(repos):
                if i >= limit:
                    break
                results.append({
                    "name": repo.full_name,
                    "url": repo.html_url,
                    "description": repo.description,
                    "language": repo.language,
                    "stars": repo.stargazers_count,
                })

            return [TextContent(type="text", text=str(results))]

        elif name == "list_branches":
            owner = arguments["owner"]
            repo_name = arguments["repo"]

            repo = github_client.get_user(owner).get_repo(repo_name)
            branches = repo.get_branches()

            branches_list = []
            for branch in branches:
                branches_list.append({
                    "name": branch.name,
                    "commit": branch.commit.sha[:7],
                })

            return [TextContent(type="text", text=str(branches_list))]

        elif name == "get_user_info":
            username = arguments["username"]
            user = github_client.get_user(username)

            result = {
                "login": user.login,
                "name": user.name,
                "bio": user.bio,
                "email": user.email,
                "location": user.location,
                "public_repos": user.public_repos,
                "followers": user.followers,
                "following": user.following,
                "profile_url": user.html_url,
                "created_at": str(user.created_at),
            }
            return [TextContent(type="text", text=str(result))]

        else:
            return [TextContent(type="text", text=f"Unknown tool: {name}")]

    except GithubException as e:
        error_msg = e.data.get("message", str(e)) if hasattr(e, "data") else str(e)
        return [TextContent(type="text", text=f"GitHub API Error: {error_msg}")]
    except Exception as e:
        return [TextContent(type="text", text=f"Error: {str(e)}")]


if __name__ == "__main__":
    import sys
    from mcp.server.stdio import stdio_server
    
    print("GitHub MCP Server is running...", file=sys.stderr)
    stdio_server(server)


