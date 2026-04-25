# 🎯 GitHub MCP Server - Getting Started

Created: April 25, 2026
Location: `/Users/vandanasaxena/IdeaProjects/github-mcp-server`

## ⚡ 30-Second Quick Start

```bash
# 1. Go to project directory
cd /Users/vandanasaxena/IdeaProjects/github-mcp-server

# 2. Run install script
bash install.sh

# 3. Add your GitHub token to .env
# Get token: https://github.com/settings/tokens

# 4. Activate virtual environment and run server
source venv/bin/activate
python server.py
```

---

## 📦 What You Have

A complete, production-ready **MCP Server for GitHub** written in Python with:

✅ **8 GitHub Tools** - Search repos, list issues, create issues, manage PRs, read files, etc.
✅ **2 Resource Types** - Access repos and user profile data
✅ **Full Documentation** - README, Quick Start, API Reference, Validation
✅ **Easy Setup** - Automated installation script
✅ **Claude Integration** - Ready for Claude Desktop
✅ **Error Handling** - Comprehensive error management
✅ **Security** - Environment-based token management

---

## 📂 Project Files

| File                         | Purpose                                |
|------------------------------|----------------------------------------|
| `server.py`                  | Main MCP server (the core application) |
| `requirements.txt`           | Python dependencies                    |
| `install.sh`                 | Automated setup script                 |
| `validate.py`                | Verification and diagnostics           |
| `README.md`                  | Full documentation                     |
| `QUICKSTART.md`              | API reference & examples               |
| `PROJECT_OVERVIEW.md`        | Complete project overview              |
| `.env.example`               | Configuration template                 |
| `claude_desktop_config.json` | Claude Desktop setup                   |

---

## 🛠️ Installation Methods

### Method 1: Automated (Recommended)

```bash
cd /Users/vandanasaxena/IdeaProjects/github-mcp-server
bash install.sh
```

### Method 2: Manual

```bash
cd /Users/vandanasaxena/IdeaProjects/github-mcp-server
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

### Method 3: Poetry

```bash
cd /Users/vandanasaxena/IdeaProjects/github-mcp-server
pip install poetry
poetry install
```

---

## 🔑 Configure GitHub Token

1. **Get Your Token:**
    - Visit: https://github.com/settings/tokens
    - Click "Generate new token (classic)"
    - Give it a name (e.g., "MCP Server")
    - Select scopes: `repo`, `read:user`, `public_repo`
    - Generate and copy

2. **Add to `.env`:**
   ```bash
   # Edit the .env file in the project root
   GITHUB_TOKEN=ghp_your_token_here_1234567890
   ```

3. **Restart Server** (if running)

---

## ▶️ Running the Server

```bash
cd /Users/vandanasaxena/IdeaProjects/github-mcp-server
source venv/bin/activate
python server.py
```

Expected output:

```
GitHub MCP Server is running...
```

The server will be ready to accept MCP client connections.

---

## 🔗 Using with Claude Desktop

1. Edit Claude Desktop config (or create if doesn't exist):
    - On Mac: `~/Library/Application Support/Claude/claude_desktop_config.json`

2. Add this configuration:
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

3. Restart Claude Desktop

4. Now you can use GitHub tools directly in Claude!

---

## 💻 Available Tools

1. **search_repositories** - Find repos by keywords
2. **get_repository** - Get repo details
3. **list_issues** - View issues (open/closed/all)
4. **create_issue** - Create new issues
5. **list_pull_requests** - View PRs
6. **get_file_content** - Read files from repos
7. **list_branches** - View repository branches
8. **get_user_info** - Get GitHub user info

## 📊 Available Resources

1. **github://repos** - Your repositories
2. **github://user** - Your profile

---

## ✅ Verify Installation

```bash
cd /Users/vandanasaxena/IdeaProjects/github-mcp-server
source venv/bin/activate
python validate.py
```

This checks:

- ✅ Python version
- ✅ Project structure
- ✅ Dependencies
- ✅ Environment configuration
- ✅ GitHub API connection

---

## 📚 Documentation Files

- **README.md** - Full overview and detailed features
- **QUICKSTART.md** - Step-by-step guide with API reference
- **PROJECT_OVERVIEW.md** - Complete project details
- **This file** - Quick reference

Pick the doc that matches what you need:

- Just starting? → Use **QUICKSTART.md**
- Need details? → Read **README.md**
- Want overview? → Check **PROJECT_OVERVIEW.md**

---

## 🧪 Test the Installation

```bash
# 1. Check everything is set up correctly
python validate.py

# 2. Start the server (in one terminal)
python server.py

# 3. In another terminal, try the example client
python example_client.py
```

---

## 🐛 Troubleshooting

### "GITHUB_TOKEN not found"

```bash
# Check .env file exists and has token
cat .env
# Should show: GITHUB_TOKEN=ghp_...
```

### "Dependencies not found"

```bash
# Reinstall dependencies
pip install -r requirements.txt
```

### "Permission denied" on install.sh

```bash
chmod +x install.sh
bash install.sh
```

### "ModuleNotFoundError: No module named 'mcp'"

```bash
# Activate virtual environment first
source venv/bin/activate
pip install -r requirements.txt
```

More help? See **QUICKSTART.md** Troubleshooting section.

---

## 🔐 Security Notes

- **Never commit .env** - Git is already configured to ignore it
- **Rotate tokens** - Periodically generate new tokens
- **Minimal scopes** - Only request permissions you need
- **Separate tokens** - Use different tokens for different apps

---

## 📝 Example Usage

### In Claude Desktop:

```
User: "Search for PyTorch repositories"
Claude: [Uses search_repositories tool]

User: "What's in the tensorflow/tensorflow README?"
Claude: [Uses get_file_content tool]

User: "List my recent repositories"
Claude: [Uses github://repos resource]
```

---

## 🚀 Next Steps

1. ✅ **Install**: Run `bash install.sh`
2. 🔑 **Configure**: Add GitHub token to `.env`
3. ✔️ **Validate**: Run `python validate.py`
4. ▶️ **Run**: Execute `python server.py`
5. 🔌 **Connect**: Configure your MCP client
6. 🎉 **Use**: Start calling GitHub tools!

---

## 💡 Tips & Tricks

- **Keep server running** - Can run in background or separate terminal
- **Multiple clients** - One server can serve multiple clients
- **Rate limits** - GitHub allows 5,000 API calls/hour (authenticated)
- **Error messages** - Detailed errors help with debugging
- **Async support** - Server uses async/await for performance

---

## 📞 Support

- **MCP Protocol**: https://modelcontextprotocol.io
- **PyGithub**: https://github.com/PyGithub/PyGithub
- **GitHub API**: https://docs.github.com/en/rest
- **GitHub Tokens**: https://github.com/settings/tokens

---

## 📋 Files Checklist

Before you start, verify these files exist:

```
✅ server.py
✅ requirements.txt
✅ install.sh
✅ validate.py
✅ .env.example
✅ README.md
✅ QUICKSTART.md
✅ PROJECT_OVERVIEW.md
✅ claude_desktop_config.json
✅ .gitignore
✅ pyproject.toml
✅ example_client.py
```

---

## ⚡ TL;DR

```bash
# Setup in one command
bash /Users/vandanasaxena/IdeaProjects/github-mcp-server/install.sh

# Edit .env with your GitHub token
# Get it from: https://github.com/settings/tokens

# Run
cd /Users/vandanasaxena/IdeaProjects/github-mcp-server
source venv/bin/activate
python server.py

# Done! 🎉
```

---

**You now have a complete GitHub MCP Server!**

For detailed guidance:

- Installation help → See **QUICKSTART.md**
- API docs → See **README.md**
- Complete overview → See **PROJECT_OVERVIEW.md**

Happy coding! 🚀

