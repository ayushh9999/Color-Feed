"""
User Authentication and Management
===================================
This file configures FastAPI-Users for authentication.

Features:
- User registration
- Login with JWT tokens
- Password reset
- Email verification
- User management

Authentication Method: JWT (JSON Web Tokens)
Token Lifetime: 1 hour (3600 seconds)
"""

# Standard library imports
import uuid  # For UUID type hints
from typing import Optional  # For optional parameters

# FastAPI imports
from fastapi import Depends, Request

# FastAPI-Users imports for authentication system
from fastapi_users import BaseUserManager, FastAPIUsers, UUIDIDMixin, models
from fastapi_users.authentication import (
    AuthenticationBackend,    # Backend authentication system
    BearerTransport,          # Bearer token transport (in Authorization header)
    JWTStrategy               # JWT token strategy
)
from fastapi_users.db import SQLAlchemyUserDatabase

# Import our User model and database dependency
from app.db import User, get_user_db

# ============================================================================
# SECRET KEY
# ============================================================================
# Secret key for signing JWT tokens and verification tokens
# WARNING: In production, this should be:
# 1. Much longer and more random
# 2. Stored in environment variables (not hardcoded)
# 3. Never committed to version control
SECRET = "sakjdhkjad872323"


# ============================================================================
# USER MANAGER
# ============================================================================
class UserManager(UUIDIDMixin, BaseUserManager[User, uuid.UUID]):
    """
    User Manager
    ------------
    Handles user-related operations and lifecycle events.
    
    Inherits from:
    - UUIDIDMixin: Adds UUID support for user IDs
    - BaseUserManager: Provides core user management functionality
    
    Lifecycle hooks:
    - on_after_register: Called after successful registration
    - on_after_forgot_password: Called when password reset requested
    - on_after_request_verify: Called when email verification requested
    """
    
    # Secret key for generating password reset tokens
    reset_password_token_secret = SECRET
    
    # Secret key for generating email verification tokens
    verification_token_secret = SECRET

    async def on_after_register(
        self,
        user: User,                     # Newly registered user
        request: Optional[Request] = None  # HTTP request (optional)
    ):
        """
        Hook called after successful user registration.
        
        In production, you might:
        - Send a welcome email
        - Log the registration
        - Trigger analytics events
        """
        print(f"User {user.id} has registered.")

    async def on_after_forgot_password(
        self,
        user: User,                     # User requesting password reset
        token: str,                     # Reset token
        request: Optional[Request] = None  # HTTP request (optional)
    ):
        """
        Hook called when user requests password reset.
        
        In production, you would:
        - Send an email with the reset token/link
        - Log the request
        """
        print(f"User {user.id} has forgot their password. Reset token: {token}")

    async def on_after_request_verify(
        self,
        user: User,                     # User requesting verification
        token: str,                     # Verification token
        request: Optional[Request] = None  # HTTP request (optional)
    ):
        """
        Hook called when user requests email verification.
        
        In production, you would:
        - Send an email with the verification token/link
        - Log the request
        """
        print(f"Verification requested for user {user.id}. Verification token: {token}")


# ============================================================================
# USER MANAGER DEPENDENCY
# ============================================================================
async def get_user_manager(
    user_db: SQLAlchemyUserDatabase = Depends(get_user_db)
):
    """
    User Manager Dependency
    -----------------------
    Provides UserManager instance for dependency injection.
    
    Args:
        user_db: User database adapter (injected)
    
    Yields:
        UserManager: User manager instance
    """
    yield UserManager(user_db)


# ============================================================================
# AUTHENTICATION CONFIGURATION
# ============================================================================

# Bearer transport: Tokens are sent in Authorization header as "Bearer <token>"
bearer_transport = BearerTransport(
    tokenUrl="auth/jwt/login"  # URL where users can login to get tokens
)


def get_jwt_strategy():
    """
    JWT Strategy Factory
    --------------------
    Creates and returns JWT strategy configuration.
    
    JWT Settings:
    - secret: Key used to sign tokens
    - lifetime_seconds: How long tokens are valid (3600 = 1 hour)
    
    Returns:
        JWTStrategy: JWT strategy configuration
    """
    return JWTStrategy(
        secret=SECRET,              # Secret key for signing tokens
        lifetime_seconds=3600       # Token expires after 1 hour
    )


# Authentication backend combines transport and strategy
auth_backend = AuthenticationBackend(
    name="jwt",                      # Backend name
    transport=bearer_transport,      # How tokens are transported
    get_strategy=get_jwt_strategy,   # How tokens are generated/validated
)


# ============================================================================
# FASTAPI-USERS INSTANCE
# ============================================================================
# Main FastAPI-Users instance that provides authentication routes
fastapi_users = FastAPIUsers[User, uuid.UUID](
    get_user_manager,  # User manager dependency
    [auth_backend]     # List of authentication backends
)


# ============================================================================
# CURRENT USER DEPENDENCY
# ============================================================================
# Dependency for getting the currently authenticated user
# Use this in route handlers: user: User = Depends(current_active_user)
# This will:
# 1. Check for valid JWT token
# 2. Verify token is not expired
# 3. Get user from database
# 4. Verify user is active (not disabled)
# 5. Return User object or raise 401 Unauthorized
current_active_user = fastapi_users.current_user(
    active=True  # Only allow active users (not disabled accounts)
)