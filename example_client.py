#!/usr/bin/env python3
"""
Example MCP client for GitHub MCP Server
Demonstrates how to use the GitHub MCP server tools and resources
"""

import asyncio
import json
from mcp.client.session import ClientSession
from mcp.client.stdio import StdioTransport


async def main():
    """Run example client"""
    print("🚀 GitHub MCP Client")
    print("=" * 50)

    # In a real scenario, you'd connect to the server
    # For now, this shows example tool calls

    example_calls = [
        {
            "tool": "search_repositories",
            "args": {
                "query": "pytorch deep learning",
                "limit": 5
            },
            "description": "Search for PyTorch repositories"
        },
        {
            "tool": "get_repository",
            "args": {
                "owner": "pytorch",
                "repo": "pytorch"
            },
            "description": "Get PyTorch repository information"
        },
        {
            "tool": "list_issues",
            "args": {
                "owner": "pytorch",
                "repo": "pytorch",
                "state": "open",
                "limit": 3
            },
            "description": "List open issues in PyTorch"
        },
        {
            "tool": "list_pull_requests",
            "args": {
                "owner": "pytorch",
                "repo": "pytorch",
                "state": "open",
                "limit": 3
            },
            "description": "List open PRs in PyTorch"
        },
        {
            "tool": "list_branches",
            "args": {
                "owner": "pytorch",
                "repo": "pytorch"
            },
            "description": "List branches in PyTorch"
        },
        {
            "tool": "get_user_info",
            "args": {
                "username": "gvanrossum"
            },
            "description": "Get info about Guido van Rossum"
        }
    ]

    print("\n📋 Available Tool Calls:\n")
    for i, call in enumerate(example_calls, 1):
        print(f"{i}. {call['description']}")
        print(f"   Tool: {call['tool']}")
        print(f"   Args: {json.dumps(call['args'], indent=4)}")
        print()


if __name__ == "__main__":
    print("\n📖 This is an example showing how to use the GitHub MCP Server\n")
    print("To run the actual server:")
    print("  1. source venv/bin/activate  (or .\\venv\\Scripts\\activate on Windows)")
    print("  2. python server.py")
    print("\nTo connect from Claude or other MCP client:")
    print("  - Configure the client to connect to the running server")
    print("  - Use the tools listed below\n")
    asyncio.run(main())

