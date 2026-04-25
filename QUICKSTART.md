# GitHub MCP Server - Quick Start Guide

## 📋 Table of Contents
1. [Installation](#installation)
2. [Configuration](#configuration)
3. [Running the Server](#running-the-server)
4. [API Reference](#api-reference)
5. [Examples](#examples)

---

## 🚀 Installation

### Option 1: Using the Install Script (Recommended)

```bash
cd /Users/vandanasaxena/IdeaProjects/github-mcp-server
bash install.sh
```

This will:
- Create a Python virtual environment
- Install all required dependencies
- Create a `.env` file template

### Option 2: Manual Installation

```bash
cd /Users/vandanasaxena/IdeaProjects/github-mcp-server
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

### Option 3: Using Poetry

```bash
cd /Users/vandanasaxena/IdeaProjects/github-mcp-server
python3 -m venv venv
source venv/bin/activate
pip install poetry
poetry install
```

---

## ⚙️ Configuration

### Step 1: Get Your GitHub Token

1. Visit [GitHub Settings → Personal Access Tokens](https://github.com/settings/tokens)
2. Click "Generate new token (classic)"
3. Fill in the token name (e.g., "MCP Server")
4. Select scopes:
   - ✅ `repo` - (For full access to repositories)
   - ✅ `read:user` - (For reading user profiles)
   - ✅ `public_repo` - (For accessing public repos)
5. Click "Generate token"
6. Copy the token immediately (you won't be able to see it again)

### Step 2: Add Token to .env

Edit `/Users/vandanasaxena/IdeaProjects/github-mcp-server/.env`:

```bash
GITHUB_TOKEN=ghp_your_token_here_1234567890
```

---

## 🏃 Running the Server

### Start the Server

```bash
cd /Users/vandanasaxena/IdeaProjects/github-mcp-server
source venv/bin/activate  # or .\\venv\\Scripts\\activate on Windows
python server.py
```

You should see:
```
GitHub MCP Server is running...
```

The server will now accept connections from MCP clients.

### Configure Claude Desktop (Optional)

1. Open Claude Desktop settings
2. Go to Developer settings → Model Context Protocol
3. Add a new server with the following configuration:

```json
{
  "mcpServers": {
    "github": {
      "command": "python",
      "args": ["/Users/vandanasaxena/IdeaProjects/github-mcp-server/server.py"],
      "env": {
        "GITHUB_TOKEN": "your_github_token_here"
      }
    }
  }
}
```

4. Restart Claude Desktop

---

## 📚 API Reference

### Tools

#### 1. **search_repositories**
Search for repositories on GitHub.

**Parameters:**
- `query` (string, required): Search query
- `limit` (integer, optional): Number of results (default: 10)

**Example:**
```
Tool: search_repositories
Args: {
  "query": "machine learning python",
  "limit": 5
}
```

---

#### 2. **get_repository**
Get detailed information about a specific repository.

**Parameters:**
- `owner` (string, required): Repository owner username
- `repo` (string, required): Repository name

**Example:**
```
Tool: get_repository
Args: {
  "owner": "pytorch",
  "repo": "pytorch"
}
```

---

#### 3. **list_issues**
List issues in a repository.

**Parameters:**
- `owner` (string, required): Repository owner username
- `repo` (string, required): Repository name
- `state` (string, optional): Filter by state - "open", "closed", "all" (default: "open")
- `limit` (integer, optional): Number of issues to return (default: 10)

**Example:**
```
Tool: list_issues
Args: {
  "owner": "pytorch",
  "repo": "pytorch",
  "state": "open",
  "limit": 5
}
```

---

#### 4. **create_issue**
Create a new issue in a repository. **Note:** You must have push access to the repository.

**Parameters:**
- `owner` (string, required): Repository owner username
- `repo` (string, required): Repository name
- `title` (string, required): Issue title
- `body` (string, optional): Issue description
- `labels` (array of strings, optional): Label names

**Example:**
```
Tool: create_issue
Args: {
  "owner": "your-username",
  "repo": "your-repo",
  "title": "Bug: Login button not responsive",
  "body": "When clicking the login button on mobile...",
  "labels": ["bug", "mobile"]
}
```

---

#### 5. **list_pull_requests**
List pull requests in a repository.

**Parameters:**
- `owner` (string, required): Repository owner username
- `repo` (string, required): Repository name
- `state` (string, optional): Filter by state - "open", "closed", "all" (default: "open")
- `limit` (integer, optional): Number of PRs to return (default: 10)

**Example:**
```
Tool: list_pull_requests
Args: {
  "owner": "pytorch",
  "repo": "pytorch",
  "state": "open",
  "limit": 3
}
```

---

#### 6. **get_file_content**
Get the content of a file from a repository.

**Parameters:**
- `owner` (string, required): Repository owner username
- `repo` (string, required): Repository name
- `path` (string, required): Path to the file (e.g., "README.md", "src/main.py")
- `ref` (string, optional): Git reference - branch, tag, or commit (default: "main")

**Example:**
```
Tool: get_file_content
Args: {
  "owner": "pytorch",
  "repo": "pytorch",
  "path": "README.md",
  "ref": "main"
}
```

---

#### 7. **list_branches**
List all branches in a repository.

**Parameters:**
- `owner` (string, required): Repository owner username
- `repo` (string, required): Repository name

**Example:**
```
Tool: list_branches
Args: {
  "owner": "pytorch",
  "repo": "pytorch"
}
```

---

#### 8. **get_user_info**
Get information about a GitHub user.

**Parameters:**
- `username` (string, required): GitHub username

**Example:**
```
Tool: get_user_info
Args: {
  "username": "guido"
}
```

---

### Resources

#### 1. **github://repos**
List authenticated user's repositories (up to 10 most recent).

**Returns:** JSON array of repositories with:
- name
- url
- description
- language
- stars

---

#### 2. **github://user**
Get authenticated user's profile information.

**Returns:** JSON object with:
- login
- name
- bio
- email
- location
- public_repos
- followers
- following

---

## 💡 Examples

### Example 1: Search for ML Projects

```
Tool: search_repositories
Args: {
  "query": "tensorflow machine learning",
  "limit": 5
}
```

**Response includes:**
- Repository name and URL
- Description
- Primary language
- Star count

---

### Example 2: Get Your Profile

**Resource:** `github://user`

Returns your GitHub profile information including follower count, public repos count, bio, location, etc.

---

### Example 3: Find Open Issues

```
Tool: list_issues
Args: {
  "owner": "numpy",
  "repo": "numpy",
  "state": "open",
  "limit": 10
}
```

Get the 10 most recent open issues from NumPy.

---

### Example 4: Read a File from GitHub

```
Tool: get_file_content
Args: {
  "owner": "tensorflow",
  "repo": "tensorflow",
  "path": "README.md",
  "ref": "master"
}
```

Fetch the README from TensorFlow's master branch.

---

### Example 5: List Repository Branches

```
Tool: list_branches
Args: {
  "owner": "kubernetes",
  "repo": "kubernetes"
}
```

See all branches in the Kubernetes repository.

---

## 🔐 Security Notes

- **Never share your GitHub token** - Keep it private and secure
- **Use limited scopes** - Only request the permissions you need
- **Rotate tokens regularly** - GitHub recommends rotating tokens periodically
- **Don't commit .env files** - The `.gitignore` is already configured to exclude `.env`
- **Use separate tokens** - Consider creating separate tokens for different applications

---

## 🐛 Troubleshooting

### Error: "GITHUB_TOKEN environment variable not set"
**Solution:** Make sure your `.env` file is in the project root directory and contains your token.

```bash
# Check if .env exists
ls -la .env
# View the content
cat .env
```

### Error: "Unrecognized SSL context factory"
**Solution:** This might be a PyGithub version issue. Try updating:
```bash
pip install --upgrade PyGithub
```

### Error: "API rate limit exceeded"
**Solution:** GitHub has rate limits. Wait 1 hour or upgrade your GitHub account for higher limits (5,000 requests/hour for authenticated users).

### Error: "Repository not found"
**Solution:** 
- Check that the repository name is correct (case-sensitive)
- Ensure you have access to the repository if it's private
- The repository must exist on GitHub

### Server starts but tools don't work
**Solution:** Restart the server after updating the `.env` file with your token.

---

## 📞 Support

For issues with:
- **PyGithub**: https://github.com/PyGithub/PyGithub
- **MCP Protocol**: https://modelcontextprotocol.io
- **GitHub API**: https://docs.github.com/en/rest

---

## 🎯 Next Steps

1. ✅ Install the server using `install.sh`
2. ✅ Add your GitHub token to `.env`
3. ✅ Run `python server.py`
4. ✅ Connect from Claude Desktop or your MCP client
5. ✅ Start using the GitHub tools!

Happy coding! 🚀

