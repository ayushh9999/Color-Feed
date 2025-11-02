"""
Main FastAPI Application
========================
This is the main application file that handles all API endpoints for the PhotoShare application.

Features:
- User authentication (register, login, password reset)
- File upload (photos and videos) to ImageKit CDN
- Feed retrieval (view all posts from all users)
- Post deletion (users can delete their own posts)
"""

# FastAPI imports for building the API
from fastapi import FastAPI, HTTPException, File, UploadFile, Form, Depends

# Import our custom schemas (data models)
from app.schemas import PostCreate, PostResponse, UserRead, UserCreate, UserUpdate

# Import database models and session management
from app.db import Post, create_db_and_tables, get_async_session, User

# SQLAlchemy imports for async database operations
from sqlalchemy.ext.asyncio import AsyncSession
from contextlib import asynccontextmanager
from sqlalchemy import select

# ImageKit CDN client for file uploads
from app.images import imagekit
from imagekitio.models.UploadFileRequestOptions import UploadFileRequestOptions

# Standard library imports for file handling
import shutil      # For copying files
import os          # For file system operations
import uuid        # For working with unique identifiers
import tempfile    # For creating temporary files

# Import authentication and user management
from app.users import auth_backend, current_active_user, fastapi_users


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Application Lifespan Manager
    ----------------------------
    This function runs when the application starts and shuts down.
    It ensures the database tables are created before the app accepts requests.
    
    Args:
        app: The FastAPI application instance
    """
    # Create all database tables on startup
    await create_db_and_tables()
    yield  # Application runs here
    # Cleanup code would go here (after yield) if needed


# Initialize the FastAPI application with lifespan manager
app = FastAPI(lifespan=lifespan)

# ============================================================================
# AUTHENTICATION ROUTES
# ============================================================================
# These routes handle user registration, login, password reset, and verification

# JWT authentication routes (login/logout with JWT tokens)
app.include_router(
    fastapi_users.get_auth_router(auth_backend),
    prefix='/auth/jwt',
    tags=["auth"]
)

# User registration route
app.include_router(
    fastapi_users.get_register_router(UserRead, UserCreate),
    prefix="/auth",
    tags=["auth"]
)

# Password reset routes
app.include_router(
    fastapi_users.get_reset_password_router(),
    prefix="/auth",
    tags=["auth"]
)

# Email verification routes
app.include_router(
    fastapi_users.get_verify_router(UserRead),
    prefix="/auth",
    tags=["auth"]
)

# User management routes (get/update user info)
app.include_router(
    fastapi_users.get_users_router(UserRead, UserUpdate),
    prefix="/users",
    tags=["users"]
)

# ============================================================================
# FILE UPLOAD ENDPOINT
# ============================================================================
@app.post("/upload")
async def upload_file(
        file: UploadFile = File(...),      # The uploaded file (required)
        caption: str = Form(""),            # Caption for the post (optional, default empty)
        user: User = Depends(current_active_user),  # Current authenticated user
        session: AsyncSession = Depends(get_async_session)  # Database session
):
    """
    Upload Photo/Video Endpoint
    ----------------------------
    Handles file uploads from authenticated users.
    
    Process:
    1. Receives file and caption from user
    2. Saves file temporarily to disk
    3. Uploads to ImageKit CDN
    4. Saves post metadata to database
    5. Returns the created post
    
    Args:
        file: The uploaded photo or video file
        caption: Text caption for the post (optional)
        user: Authenticated user (auto-injected)
        session: Database session (auto-injected)
    
    Returns:
        Post: The created post object with URL and metadata
    
    Raises:
        HTTPException: If upload fails or user is not authenticated
    """
    temp_file_path = None  # Track temporary file path for cleanup

    try:
        # ========================================
        # Step 1: Save uploaded file temporarily
        # ========================================
        # Create a temporary file with the same extension as uploaded file
        with tempfile.NamedTemporaryFile(
            delete=False,  # Don't auto-delete, we'll delete manually
            suffix=os.path.splitext(file.filename)[1]  # Preserve file extension
        ) as temp_file:
            temp_file_path = temp_file.name  # Store path for cleanup
            shutil.copyfileobj(file.file, temp_file)  # Copy uploaded data to temp file

        # ========================================
        # Step 2: Upload to ImageKit CDN
        # ========================================
        upload_result = imagekit.upload_file(
            file=open(temp_file_path, "rb"),  # Open temp file in binary read mode
            file_name=file.filename,           # Use original filename
            options=UploadFileRequestOptions(
                use_unique_file_name=True,     # ImageKit will generate unique name
                tags=["backend-upload"]         # Tag for organization
            )
        )

        # ========================================
        # Step 3: Save to database if upload successful
        # ========================================
        if upload_result.response_metadata.http_status_code == 200:
            # Create new Post record
            post = Post(
                user_id=user.id,         # Link to the user who uploaded
                caption=caption,          # User's caption text
                url=upload_result.url,   # CDN URL of uploaded file
                # Determine file type based on MIME type
                file_type="video" if file.content_type.startswith("video/") else "image",
                file_name=upload_result.name  # Unique filename from ImageKit
            )
            session.add(post)           # Add to database session
            await session.commit()      # Save to database
            await session.refresh(post) # Reload to get auto-generated fields (id, created_at)
            return post                 # Return the created post

    except Exception as e:
        # If any error occurs, return 500 error with details
        raise HTTPException(status_code=500, detail=str(e))
        
    finally:
        # ========================================
        # Step 4: Cleanup (always runs)
        # ========================================
        # Delete temporary file if it exists
        if temp_file_path and os.path.exists(temp_file_path):
            os.unlink(temp_file_path)
        # Close the uploaded file stream
        file.file.close()

# ============================================================================
# FEED ENDPOINT - Get All Posts
# ============================================================================
@app.get("/feed")
async def get_feed(
        session: AsyncSession = Depends(get_async_session),  # Database session
        user: User = Depends(current_active_user),            # Current authenticated user
):
    """
    Get Feed Endpoint
    -----------------
    Retrieves all posts from all users, ordered by most recent first.
    Includes user email and ownership information for each post.
    
    Process:
    1. Fetch all posts from database (newest first)
    2. Fetch all users to get their email addresses
    3. Combine post data with user information
    4. Mark which posts belong to current user
    
    Args:
        session: Database session (auto-injected)
        user: Current authenticated user (auto-injected)
    
    Returns:
        dict: {"posts": [list of post dictionaries with user info]}
    """
    
    # ========================================
    # Step 1: Fetch all posts (newest first)
    # ========================================
    result = await session.execute(
        select(Post).order_by(Post.created_at.desc())  # Most recent posts first
    )
    posts = [row[0] for row in result.all()]  # Extract Post objects from result rows

    # ========================================
    # Step 2: Fetch all users and create lookup dictionary
    # ========================================
    result = await session.execute(select(User))  # Get all users
    users = [row[0] for row in result.all()]      # Extract User objects
    # Create a dictionary mapping user_id -> email for quick lookup
    user_dict = {u.id: u.email for u in users}

    # ========================================
    # Step 3: Build response with post + user data
    # ========================================
    posts_data = []
    for post in posts:
        posts_data.append(
            {
                "id": str(post.id),              # Post ID (converted to string)
                "user_id": str(post.user_id),    # User ID who created post
                "caption": post.caption,          # Post caption text
                "url": post.url,                  # CDN URL of the photo/video
                "file_type": post.file_type,      # "image" or "video"
                "file_name": post.file_name,      # Original filename
                "created_at": post.created_at.isoformat(),  # Timestamp in ISO format
                "is_owner": post.user_id == user.id,  # True if current user owns this post
                "email": user_dict.get(post.user_id, "Unknown")  # Email of post creator
            }
        )

    # Return all posts with enriched data
    return {"posts": posts_data}


# ============================================================================
# DELETE POST ENDPOINT
# ============================================================================
@app.delete("/posts/{post_id}")
async def delete_post(
        post_id: str,  # Post ID from URL path
        session: AsyncSession = Depends(get_async_session),  # Database session
        user: User = Depends(current_active_user),  # Current authenticated user
):
    """
    Delete Post Endpoint
    --------------------
    Allows users to delete their own posts.
    
    Process:
    1. Convert post_id string to UUID
    2. Find the post in database
    3. Verify the post exists
    4. Verify current user owns the post
    5. Delete the post
    
    Args:
        post_id: UUID string of the post to delete
        session: Database session (auto-injected)
        user: Current authenticated user (auto-injected)
    
    Returns:
        dict: Success message
    
    Raises:
        HTTPException 404: If post not found
        HTTPException 403: If user doesn't own the post
        HTTPException 500: If any other error occurs
    """
    try:
        # ========================================
        # Step 1: Convert string ID to UUID
        # ========================================
        post_uuid = uuid.UUID(post_id)  # Convert string to UUID object

        # ========================================
        # Step 2: Find the post in database
        # ========================================
        result = await session.execute(
            select(Post).where(Post.id == post_uuid)  # Query by UUID
        )
        post = result.scalars().first()  # Get first result (or None)

        # ========================================
        # Step 3: Verify post exists
        # ========================================
        if not post:
            raise HTTPException(
                status_code=404,
                detail="Post not found"
            )

        # ========================================
        # Step 4: Verify ownership
        # ========================================
        if post.user_id != user.id:
            raise HTTPException(
                status_code=403,  # Forbidden
                detail="You don't have permission to delete this post"
            )

        # ========================================
        # Step 5: Delete the post
        # ========================================
        await session.delete(post)  # Mark for deletion
        await session.commit()      # Commit the deletion

        # Return success message
        return {"success": True, "message": "Post deleted successfully"}
        
    except Exception as e:
        # Catch any unexpected errors
        raise HTTPException(status_code=500, detail=str(e))
