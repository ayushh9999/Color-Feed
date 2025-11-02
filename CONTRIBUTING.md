# 🤝 Contributing to Color Feed

First off, thank you for considering contributing to Color Feed! 🎉 It's people like you that make Color Feed such a great tool.

## 📋 Table of Contents

- [Code of Conduct](#-code-of-conduct)
- [Getting Started](#-getting-started)
- [How Can I Contribute?](#-how-can-i-contribute)
- [Development Setup](#-development-setup)
- [Coding Guidelines](#-coding-guidelines)
- [Commit Message Guidelines](#-commit-message-guidelines)
- [Pull Request Process](#-pull-request-process)

---

## 📜 Code of Conduct

This project and everyone participating in it is governed by our Code of Conduct. By participating, you are expected to uphold this code. Please report unacceptable behavior to the project maintainer.

### Our Pledge

- 🤝 Be welcoming and inclusive
- 🌟 Be respectful of differing viewpoints
- 💡 Accept constructive criticism gracefully
- 🎯 Focus on what's best for the community
- 💖 Show empathy towards other community members

---

## 🚀 Getting Started

### Prerequisites

- Python 3.13 or higher
- Git
- Code editor (VS Code recommended)
- Basic knowledge of FastAPI and Streamlit

### Development Tools

- [uv](https://github.com/astral-sh/uv) - Fast Python package manager
- [Black](https://github.com/psf/black) - Code formatter (optional)
- [Ruff](https://github.com/astral-sh/ruff) - Linter (optional)

---

## 💡 How Can I Contribute?

### Reporting Bugs 🐛

Before creating bug reports, please check existing issues. When creating a bug report, include:

- **Clear title and description**
- **Steps to reproduce** the problem
- **Expected behavior**
- **Actual behavior**
- **Screenshots** (if applicable)
- **Environment details** (OS, Python version, etc.)

**Bug Report Template:**
```markdown
**Describe the bug**
A clear and concise description of what the bug is.

**To Reproduce**
Steps to reproduce the behavior:
1. Go to '...'
2. Click on '....'
3. See error

**Expected behavior**
What you expected to happen.

**Screenshots**
If applicable, add screenshots.

**Environment:**
 - OS: [e.g. Windows 11]
 - Python Version: [e.g. 3.13]
 - Browser: [e.g. chrome, safari]
```

### Suggesting Features ✨

Feature suggestions are welcome! Please provide:

- **Clear title and description**
- **Use case** - Why is this feature needed?
- **Proposed solution** - How should it work?
- **Alternatives considered**
- **Additional context** (mockups, examples, etc.)

### Improving Documentation 📚

Documentation improvements are always appreciated:

- Fix typos or unclear explanations
- Add examples and use cases
- Improve code comments
- Translate documentation
- Create tutorials or guides

### Code Contributions 👨‍💻

1. Look for issues tagged with `good first issue` or `help wanted`
2. Comment on the issue to claim it
3. Fork the repository
4. Create a feature branch
5. Make your changes
6. Submit a pull request

---

## 🛠️ Development Setup

### 1. Fork and Clone

```bash
# Fork the repo on GitHub, then clone your fork
git clone https://github.com/YOUR_USERNAME/Color-Feed.git
cd Color-Feed
```

### 2. Set Up Environment

```bash
# Create virtual environment
uv venv

# Activate it
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Linux/Mac

# Install dependencies
uv sync
```

### 3. Configure Environment

Create a `.env` file:

```env
IMAGEKIT_PRIVATE_KEY=your_key
IMAGEKIT_PUBLIC_KEY=your_key
IMAGEKIT_URL=your_url
SECRET=development_secret_key
```

### 4. Create a Branch

```bash
git checkout -b feature/your-feature-name
```

### 5. Make Changes

Write your code following our [coding guidelines](#-coding-guidelines).

### 6. Test Your Changes

```bash
# Run backend
python main.py

# In another terminal, run frontend
streamlit run frontend.py

# Test all features manually
```

### 7. Commit and Push

```bash
git add .
git commit -m "feat: add amazing feature"
git push origin feature/your-feature-name
```

### 8. Create Pull Request

Go to GitHub and create a pull request from your branch.

---

## 📏 Coding Guidelines

### Python Style Guide

We follow [PEP 8](https://pep8.org/) with some modifications:

#### General Rules

- ✅ Use 4 spaces for indentation (no tabs)
- ✅ Maximum line length: 100 characters
- ✅ Use meaningful variable names
- ✅ Add docstrings to all functions
- ✅ Add comments for complex logic

#### Example: Good Code

```python
def calculate_post_engagement(post: Post) -> float:
    """
    Calculate Engagement Score
    --------------------------
    Calculates engagement score based on likes and comments.
    
    Args:
        post: Post object with likes and comments
    
    Returns:
        float: Engagement score (0-100)
    """
    # Calculate base score from likes
    likes_score = min(post.likes * 2, 50)
    
    # Add comment bonus
    comments_score = min(post.comments * 5, 50)
    
    # Return total engagement
    return likes_score + comments_score
```

#### Example: Bad Code

```python
def calc(p):
    # calculate something
    l=p.likes*2
    c=p.comments*5
    return l+c if l<50 else 50+c if c<50 else 100
```

### File Organization

```python
# 1. Standard library imports
import os
import uuid
from datetime import datetime

# 2. Third-party imports
from fastapi import FastAPI, HTTPException
from sqlalchemy import Column, String

# 3. Local imports
from app.db import Base
from app.schemas import PostCreate
```

### Docstring Format

Use Google-style docstrings:

```python
def create_post(user_id: str, caption: str, file_url: str) -> Post:
    """
    Create a new post in the database.
    
    This function creates a new post record with the provided
    information and returns the created post object.
    
    Args:
        user_id: UUID string of the post owner
        caption: Text caption for the post
        file_url: URL where the media file is stored
    
    Returns:
        Post: Newly created post object
    
    Raises:
        ValueError: If user_id is invalid
        HTTPException: If database operation fails
    
    Example:
        >>> post = create_post("user-123", "Hello!", "http://...")
        >>> print(post.id)
        "post-456"
    """
    # Implementation here
```

### Error Handling

Always provide meaningful error messages:

```python
# Good ✅
if not user_id:
    raise ValueError("User ID is required and cannot be empty")

# Bad ❌
if not user_id:
    raise ValueError("Invalid input")
```

### Comments

Add comments for:
- Complex algorithms
- Business logic
- Non-obvious code
- TODO items

```python
# ========================================
# Calculate User Statistics
# ========================================
# We need to count posts, followers, and following
# separately because of the join complexity

# TODO: Optimize this query - it's slow with many users
user_stats = await session.execute(
    select(
        func.count(Post.id).label('post_count'),
        # ... more code
    )
)
```

---

## 💬 Commit Message Guidelines

We follow [Conventional Commits](https://www.conventionalcommits.org/):

### Format

```
<type>(<scope>): <subject>

<body>

<footer>
```

### Types

- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting, etc.)
- `refactor`: Code refactoring
- `test`: Adding tests
- `chore`: Maintenance tasks

### Examples

```bash
# Feature
feat(upload): add video thumbnail generation

# Bug fix
fix(auth): resolve JWT token expiration issue

# Documentation
docs(readme): update installation instructions

# Style
style(frontend): improve button hover animations

# Refactor
refactor(db): optimize post query performance

# Multiple changes
feat(feed): add pagination and infinite scroll

- Implement cursor-based pagination
- Add loading states
- Cache previous pages
- Update API endpoint
```

### Scope

Specify the area of change:
- `auth` - Authentication
- `upload` - Upload functionality
- `feed` - Feed display
- `db` - Database
- `api` - API endpoints
- `ui` - User interface
- `docs` - Documentation

---

## 🔄 Pull Request Process

### Before Submitting

1. ✅ Test your changes thoroughly
2. ✅ Update documentation if needed
3. ✅ Add comments to complex code
4. ✅ Ensure code follows style guidelines
5. ✅ Write clear commit messages

### PR Template

```markdown
## Description
Brief description of what this PR does.

## Type of Change
- [ ] Bug fix (non-breaking change which fixes an issue)
- [ ] New feature (non-breaking change which adds functionality)
- [ ] Breaking change (fix or feature that would cause existing functionality to not work as expected)
- [ ] Documentation update

## How Has This Been Tested?
Describe the tests you ran.

## Screenshots (if applicable)
Add screenshots to help explain your changes.

## Checklist
- [ ] My code follows the style guidelines
- [ ] I have commented my code, particularly in hard-to-understand areas
- [ ] I have made corresponding changes to the documentation
- [ ] My changes generate no new warnings
- [ ] I have tested my changes
```

### Review Process

1. 👀 Maintainer will review your PR
2. 💬 Address any feedback
3. ✅ Once approved, PR will be merged
4. 🎉 You'll be added to contributors!

### After Your PR is Merged

1. Delete your feature branch
2. Pull the latest changes from main
3. Update your fork

```bash
git checkout main
git pull upstream main
git push origin main
```

---

## 🏆 Recognition

Contributors will be:
- 📝 Listed in the project README
- 🏅 Credited in release notes
- 💖 Thanked in commit messages

---

## 🆘 Need Help?

- 💬 Join our discussions on GitHub
- 📧 Email the maintainer
- 🐛 Open an issue with questions

---

## 🌟 Star Contributors

<!-- Add contributors here -->

---

<div align="center">

**Thank you for contributing to Color Feed! 🎉**

Every contribution, no matter how small, is valued and appreciated! ❤️

</div>
