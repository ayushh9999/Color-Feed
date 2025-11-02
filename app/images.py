"""
ImageKit CDN Configuration
===========================
This file configures ImageKit for cloud file storage.

ImageKit is a CDN (Content Delivery Network) service that:
- Stores photos and videos in the cloud
- Delivers files quickly worldwide
- Provides image/video optimization
- Handles file transformations

Configuration is loaded from .env file for security.
"""

# Load environment variables from .env file
from dotenv import load_dotenv

# ImageKit Python SDK
from imagekitio import ImageKit

# OS module for reading environment variables
import os

# ============================================================================
# LOAD ENVIRONMENT VARIABLES
# ============================================================================
# Load variables from .env file into environment
# This keeps sensitive credentials out of source code
load_dotenv()

# ============================================================================
# IMAGEKIT CLIENT
# ============================================================================
# Initialize ImageKit client with credentials from environment variables
imagekit = ImageKit(
    # Private key for authentication (keep secret!)
    private_key=os.getenv("IMAGEKIT_PRIVATE_KEY"),
    
    # Public key for client-side uploads
    public_key=os.getenv("IMAGEKIT_PUBLIC_KEY"),
    
    # URL endpoint for accessing uploaded files
    # Format: https://ik.imagekit.io/your_imagekit_id
    url_endpoint=os.getenv("IMAGEKIT_URL"),
)

# This imagekit client is imported in app.py for uploading files