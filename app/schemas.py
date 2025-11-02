"""
Pydantic Schemas (Data Models)
===============================
This file defines data validation schemas for API requests and responses.

Pydantic automatically:
- Validates data types
- Converts data types when possible
- Provides clear error messages
- Generates API documentation

Schema Types:
- PostCreate: Data needed to create a new post
- PostResponse: Data returned when retrieving posts
- UserRead: User data for reading (excludes password)
- UserCreate: User data for registration
- UserUpdate: User data for updating profile
"""

# Pydantic for data validation
from pydantic import BaseModel

# FastAPI-Users schemas for user management
from fastapi_users import schemas

# UUID for user IDs
import uuid


# ============================================================================
# POST SCHEMAS
# ============================================================================
class PostCreate(BaseModel):
    """
    Post Creation Schema
    --------------------
    Data required when creating a new post.
    
    Fields:
    - title: Post title (currently not used in UI but defined here)
    - content: Post content (currently not used in UI but defined here)
    
    Note: The actual upload endpoint uses Form data (file + caption)
    rather than this schema. This schema could be used for future features.
    """
    title: str    # Post title
    content: str  # Post content


class PostResponse(BaseModel):
    """
    Post Response Schema
    --------------------
    Data returned when retrieving posts from the API.
    
    Fields:
    - title: Post title
    - content: Post content
    
    Note: The actual feed endpoint returns a different structure
    with url, caption, file_type, etc. This schema could be updated
    to match the actual response structure.
    """
    title: str    # Post title
    content: str  # Post content


# ============================================================================
# USER SCHEMAS
# ============================================================================
class UserRead(schemas.BaseUser[uuid.UUID]):
    """
    User Read Schema
    ----------------
    Data returned when retrieving user information.
    
    Inherited fields from BaseUser:
    - id: User's unique UUID
    - email: User's email address
    - is_active: Whether account is active
    - is_superuser: Whether user has admin privileges
    - is_verified: Whether email is verified
    
    Note: Password is NOT included for security
    """
    pass  # Uses all fields from BaseUser, no custom fields


class UserCreate(schemas.BaseUserCreate):
    """
    User Creation Schema
    --------------------
    Data required when registering a new user.
    
    Inherited fields from BaseUserCreate:
    - email: User's email address (required, must be unique)
    - password: User's password (required, will be hashed)
    - is_active: Whether account is active (optional, default True)
    - is_superuser: Whether user has admin privileges (optional, default False)
    - is_verified: Whether email is verified (optional, default False)
    """
    pass  # Uses all fields from BaseUserCreate, no custom fields


class UserUpdate(schemas.BaseUserUpdate):
    """
    User Update Schema
    ------------------
    Data that can be updated for an existing user.
    
    Inherited fields from BaseUserUpdate:
    - password: New password (optional)
    - email: New email address (optional)
    - is_active: Update active status (optional)
    - is_superuser: Update admin status (optional)
    - is_verified: Update verification status (optional)
    
    Note: All fields are optional. Only provided fields will be updated.
    """
    pass  # Uses all fields from BaseUserUpdate, no custom fields