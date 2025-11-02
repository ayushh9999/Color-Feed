"""
Database Models and Configuration
==================================
This file defines all database models (tables) and database connection settings.

Tables:
- User: Stores user accounts (email, password, etc.)
- Post: Stores photos/videos shared by users

Database: SQLite with async support (aiosqlite)
"""

# Standard library imports
from collections.abc import AsyncGenerator  # For type hints with async generators
import uuid  # For generating unique IDs

# SQLAlchemy imports for database ORM
from sqlalchemy import Column, String, Text, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import UUID  # UUID type works with SQLite too
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase, relationship

# Datetime for timestamps
from datetime import datetime

# FastAPI-Users imports for authentication
from fastapi_users.db import SQLAlchemyUserDatabase, SQLAlchemyBaseUserTableUUID
from fastapi import Depends

# ============================================================================
# DATABASE CONFIGURATION
# ============================================================================
# SQLite database file path
# Format: sqlite+aiosqlite:///./filename.db
# - sqlite: Database type
# - aiosqlite: Async driver
# - ./test.db: Database file in current directory
DATABASE_URL = "sqlite+aiosqlite:///./test.db"


# ============================================================================
# BASE CLASS
# ============================================================================
class Base(DeclarativeBase):
    """
    Base class for all database models.
    All model classes inherit from this to become database tables.
    """
    pass


# ============================================================================
# USER MODEL
# ============================================================================
class User(SQLAlchemyBaseUserTableUUID, Base):
    """
    User Model
    ----------
    Stores user account information.
    
    Inherited fields from SQLAlchemyBaseUserTableUUID:
    - id: UUID primary key
    - email: User's email address (unique)
    - hashed_password: Encrypted password
    - is_active: Whether account is active
    - is_superuser: Whether user has admin privileges
    - is_verified: Whether email is verified
    
    Custom fields:
    - posts: Relationship to user's posts
    """
    # One-to-many relationship: One user can have many posts
    posts = relationship(
        "Post",              # Related model name
        back_populates="user"  # Reverse relationship field name
    )


# ============================================================================
# POST MODEL
# ============================================================================
class Post(Base):
    """
    Post Model
    ----------
    Stores information about uploaded photos and videos.
    
    Fields:
    - id: Unique identifier (UUID)
    - user_id: ID of user who created post
    - caption: Text caption for the post
    - url: CDN URL where file is hosted
    - file_type: "image" or "video"
    - file_name: Original filename
    - created_at: Timestamp when post was created
    """
    __tablename__ = "posts"  # Table name in database

    # Primary key - unique ID for each post
    id = Column(
        UUID(as_uuid=True),  # Store as UUID type
        primary_key=True,     # This is the primary key
        default=uuid.uuid4    # Auto-generate UUID for new posts
    )
    
    # Foreign key linking to User table
    user_id = Column(
        UUID(as_uuid=True),           # UUID type to match User.id
        ForeignKey("user.id"),        # References id column in user table
        nullable=False                 # Must have a user (required)
    )
    
    # Caption text (can be long, optional)
    caption = Column(Text)
    
    # URL where file is stored (required)
    url = Column(
        String,           # Variable length string
        nullable=False    # Must have URL (required)
    )
    
    # File type: "image" or "video" (required)
    file_type = Column(
        String,
        nullable=False
    )
    
    # Original filename (required)
    file_name = Column(
        String,
        nullable=False
    )
    
    # Timestamp when post was created
    created_at = Column(
        DateTime,                 # Date and time type
        default=datetime.utcnow   # Auto-set to current time
    )

    # Many-to-one relationship: Many posts belong to one user
    user = relationship(
        "User",               # Related model name
        back_populates="posts"  # Reverse relationship field name
    )


# ============================================================================
# DATABASE ENGINE AND SESSION
# ============================================================================
# Create async database engine
engine = create_async_engine(
    DATABASE_URL,  # Connection string
)

# Create async session maker (factory for database sessions)
async_session_maker = async_sessionmaker(
    engine,                # Database engine to use
    expire_on_commit=False  # Don't expire objects after commit
)


# ============================================================================
# DATABASE INITIALIZATION
# ============================================================================
async def create_db_and_tables():
    """
    Create all database tables.
    This runs at application startup.
    Creates tables if they don't exist (won't recreate existing tables).
    """
    async with engine.begin() as conn:
        # Run the create_all operation synchronously within async context
        await conn.run_sync(Base.metadata.create_all)


# ============================================================================
# SESSION DEPENDENCY
# ============================================================================
async def get_async_session() -> AsyncGenerator[AsyncSession, None]:
    """
    Database Session Dependency
    ----------------------------
    Provides a database session for each request.
    Automatically closes session when request is complete.
    
    This is used with FastAPI's Depends() to inject database sessions
    into route handlers.
    
    Yields:
        AsyncSession: Database session for executing queries
    """
    async with async_session_maker() as session:
        yield session  # Provide session to caller


# ============================================================================
# USER DATABASE DEPENDENCY
# ============================================================================
async def get_user_db(session: AsyncSession = Depends(get_async_session)):
    """
    User Database Dependency
    ------------------------
    Provides a FastAPI-Users database adapter for user operations.
    
    This is used by FastAPI-Users for authentication operations
    (login, register, etc.)
    
    Args:
        session: Database session (injected by Depends)
    
    Yields:
        SQLAlchemyUserDatabase: User database adapter
    """
    yield SQLAlchemyUserDatabase(session, User)