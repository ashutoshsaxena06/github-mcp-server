# GitHub MCP Server

A Model Context Protocol (MCP) server for GitHub integration in Python. This server provides tools and resources to interact with GitHub repositories, issues, pull requests, and more through the MCP protocol.

## Features

### Tools
- **get_repository** - Get detailed information about a repository
- **list_issues** - List issues in a repository (open, closed, or all)
- **create_issue** - Create a new issue with title, description, and labels
- **list_pull_requests** - List pull requests in a repository
- **get_file_content** - Get content of a file from a repository
- **search_repositories** - Search for repositories on GitHub
- **list_branches** - List all branches in a repository
- **get_user_info** - Get information about a GitHub user

### Resources
- **github://repos** - List user repositories
- **github://user** - Get authenticated user profile information

## Installation

1. **Clone or create the project directory:**
```bash
cd /Users/vandanasaxena/IdeaProjects/github-mcp-server
```

2. **Create a virtual environment:**
```bash
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables:**
```bash
cp .env.example .env
# Edit .env and add your GitHub Personal Access Token
```

## Configuration

### Getting a GitHub Personal Access Token

1. Go to [GitHub Settings → Developer Settings → Personal Access Tokens](https://github.com/settings/tokens)
2. Click "Generate new token (classic)"
3. Give it a descriptive name
4. Select the following scopes:
   - `repo` - Full control of private repositories
   - `read:user` - Read user profile data
   - `public_repo` - Access public repositories
5. Click "Generate token"
6. Copy the token and add it to your `.env` file

## Usage

### Running the Server

```bash
python server.py
```

The server will start and be ready to accept MCP protocol connections.

### Using with Claude or other MCP Clients

Configure your MCP client to connect to this server. For example, in Claude Desktop's `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "github": {
      "command": "python",
      "args": ["/Users/vandanasaxena/IdeaProjects/github-mcp-server/server.py"],
      "env": {
        "GITHUB_TOKEN": "your_token_here"
      }
    }
  }
}
```

## Example Tool Calls

### Get Repository Information
```
Tool: get_repository
Arguments: {
  "owner": "pytorch",
  "repo": "pytorch"
}
```

### List Open Issues
```
Tool: list_issues
Arguments: {
  "owner": "pytorch",
  "repo": "pytorch",
  "state": "open",
  "limit": 5
}
```

### Create an Issue
```
Tool: create_issue
Arguments: {
  "owner": "your-username",
  "repo": "your-repo",
  "title": "Bug: Something is broken",
  "body": "Description of the issue...",
  "labels": ["bug", "critical"]
}
```

### Search Repositories
```
Tool: search_repositories
Arguments: {
  "query": "python pytorch",
  "limit": 10
}
```

## Architecture

The server uses:
- **mcp** - Model Context Protocol SDK for Python
- **PyGithub** - Python library for GitHub API v3
- **pydantic** - Data validation
- **python-dotenv** - Environment variable management

## Error Handling

The server includes error handling for:
- Missing or invalid GitHub tokens
- API rate limits
- Invalid repository/user references
- File not found errors
- General exception handling

## Security Considerations

- Never commit your `.env` file with real tokens
- Use GitHub Personal Access Tokens with minimal required scopes
- Consider using a separate token for each application
- Rotate tokens regularly

## License

MIT

## Contributing

Feel free to extend this MCP server with additional GitHub tools and resources.

## Troubleshooting

### "GITHUB_TOKEN environment variable not set"
Make sure you've created a `.env` file and added your GitHub token. The server reads this on startup.

### "API rate limit exceeded"
GitHub has API rate limits (60 requests per hour for unauthenticated, 5000 for authenticated). Wait before making more requests.

### "Repository not found"
Check that the owner and repository names are correct, and that the repository is public or you have access to it.

