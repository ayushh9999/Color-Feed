# 🚀 Git Setup Guide for Color Feed

This guide will help you push your Color Feed project to GitHub.

## 📋 Prerequisites

- Git installed on your system
- GitHub account created
- Repository created: https://github.com/ayushh9999/Color-Feed.git

## 🔧 Step-by-Step Setup

### Step 1: Navigate to Your Project

```bash
cd "c:\Users\AYUSH MONDAL\OneDrive\Desktop\fastapi-app\FastAPIPhotoVideoSharing"
```

### Step 2: Initialize Git (if not already done)

```bash
git init
```

### Step 3: Configure Git (First Time Only)

```bash
# Set your name
git config --global user.name "Ayush Mondal"

# Set your email (use your GitHub email)
git config --global user.email "your-email@example.com"
```

### Step 4: Add Remote Repository

```bash
git remote add origin https://github.com/ayushh9999/Color-Feed.git
```

**Verify remote:**
```bash
git remote -v
```

### Step 5: Add All Files

```bash
# Add all files to staging
git add .

# Or add specific files
git add README.md CONTRIBUTING.md LICENSE .gitignore
git add app/ main.py frontend.py pyproject.toml
```

**Check status:**
```bash
git status
```

### Step 6: Create Your First Commit

```bash
git commit -m "🎉 Initial commit: Color Feed v1.0

✨ Features:
- User authentication with JWT
- Photo and video upload
- Social feed with posts
- Colorful, cheerful UI design
- ImageKit CDN integration
- Comprehensive documentation

📚 Documentation:
- README with emojis and diagrams
- CONTRIBUTING guidelines
- Code comments throughout
- API documentation

🛠️ Tech Stack:
- FastAPI backend
- Streamlit frontend
- SQLite database
- Python 3.13"
```

### Step 7: Create Main Branch (if needed)

```bash
# Check current branch
git branch

# Rename to main if on master
git branch -M main
```

### Step 8: Push to GitHub

```bash
# First push (sets upstream)
git push -u origin main

# For subsequent pushes
git push
```

## 🔐 Authentication Options

### Option 1: Personal Access Token (Recommended)

1. Go to GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Click "Generate new token (classic)"
3. Give it a name: "Color Feed Repo Access"
4. Select scopes: `repo` (Full control of private repositories)
5. Click "Generate token"
6. **Copy the token immediately** (you won't see it again!)

When pushing, use:
- **Username:** ayushh9999
- **Password:** [your token]

### Option 2: GitHub CLI

```bash
# Install GitHub CLI
winget install --id GitHub.cli

# Authenticate
gh auth login

# Push
git push
```

### Option 3: SSH Key

```bash
# Generate SSH key
ssh-keygen -t ed25519 -C "your-email@example.com"

# Add to SSH agent
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519

# Copy public key
cat ~/.ssh/id_ed25519.pub

# Add to GitHub: Settings → SSH and GPG keys → New SSH key

# Change remote to SSH
git remote set-url origin git@github.com:ayushh9999/Color-Feed.git
```

## 📝 Common Git Commands

### Check Status
```bash
git status
```

### Add Files
```bash
# Add all files
git add .

# Add specific file
git add filename.py

# Add all Python files
git add *.py
```

### Commit Changes
```bash
# Commit with message
git commit -m "feat: add new feature"

# Amend last commit
git commit --amend
```

### View History
```bash
# View commit history
git log

# View compact history
git log --oneline

# View last 5 commits
git log -5
```

### Branch Management
```bash
# List branches
git branch

# Create new branch
git checkout -b feature/new-feature

# Switch branch
git checkout main

# Merge branch
git merge feature/new-feature

# Delete branch
git branch -d feature/new-feature
```

### Push and Pull
```bash
# Push to remote
git push

# Pull from remote
git pull

# Force push (careful!)
git push -f
```

## 🔄 Updating Your Repository

### After Making Changes

```bash
# 1. Check what changed
git status

# 2. Add changes
git add .

# 3. Commit with message
git commit -m "docs: update README with new features"

# 4. Push to GitHub
git push
```

## 🐛 Troubleshooting

### Problem: "fatal: not a git repository"

**Solution:**
```bash
git init
```

### Problem: "remote origin already exists"

**Solution:**
```bash
git remote remove origin
git remote add origin https://github.com/ayushh9999/Color-Feed.git
```

### Problem: "Authentication failed"

**Solution:**
- Use Personal Access Token instead of password
- Or configure SSH authentication

### Problem: "refusing to merge unrelated histories"

**Solution:**
```bash
git pull origin main --allow-unrelated-histories
```

### Problem: Large files error

**Solution:**
```bash
# Remove from Git tracking
git rm --cached large-file.db

# Add to .gitignore
echo "*.db" >> .gitignore

# Commit
git commit -m "chore: remove database file"
```

## 📦 Before Pushing Checklist

- [ ] `.env` file is in `.gitignore` ✅
- [ ] No sensitive data in code ✅
- [ ] `test.db` is in `.gitignore` ✅
- [ ] README is complete ✅
- [ ] All code is commented ✅
- [ ] No temporary files included ✅
- [ ] License file included ✅

## 🎉 After First Push

1. Visit: https://github.com/ayushh9999/Color-Feed
2. Check that all files are there
3. View the beautiful README
4. Set repository description:
   > 🌈 A vibrant, cheerful social media platform for sharing photos and videos! Built with FastAPI & Streamlit ✨

5. Add topics:
   - `fastapi`
   - `streamlit`
   - `python`
   - `social-media`
   - `photo-sharing`
   - `jwt-authentication`
   - `imagekit`
   - `sqlalchemy`

6. Enable GitHub Pages (if you want to host docs)

## 🔄 Regular Workflow

```bash
# 1. Make changes to code
# ... edit files ...

# 2. Check what changed
git status
git diff

# 3. Stage changes
git add .

# 4. Commit with descriptive message
git commit -m "feat: add user profile page"

# 5. Push to GitHub
git push

# That's it! 🎉
```

## 📚 Learn More

- [Git Documentation](https://git-scm.com/doc)
- [GitHub Guides](https://guides.github.com/)
- [Conventional Commits](https://www.conventionalcommits.org/)

## 🆘 Need Help?

If you encounter issues:
1. Check this guide carefully
2. Search the error message online
3. Ask in GitHub Discussions
4. Contact repository maintainer

---

<div align="center">

**🎉 Happy Coding! 🚀**

Made with ❤️ for the Color Feed community

</div>
