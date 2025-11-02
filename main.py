"""
Backend Server Startup Script
==============================
This is the entry point for running the FastAPI backend server.

To run the server, execute:
    python main.py

Or with uv:
    uv run python main.py

The server will start on:
    http://localhost:8000

API Documentation available at:
    http://localhost:8000/docs (Swagger UI)
    http://localhost:8000/redoc (ReDoc)
"""

# Uvicorn is an ASGI server for running FastAPI applications
import uvicorn


# ============================================================================
# SERVER STARTUP
# ============================================================================
if __name__ == "__main__":
    """
    Start the FastAPI server using Uvicorn.
    
    Server Configuration:
    - app.app:app: The FastAPI application instance
      * First "app": Python module (app/__init__.py or app/app.py)
      * Second "app": Python file (app.py)
      * Third ":app": Variable name (app = FastAPI(...))
    
    - host="0.0.0.0": Listen on all network interfaces
      * Allows access from other devices on network
      * Can access via: localhost, 127.0.0.1, or local IP
    
    - port=8000: Server listens on port 8000
      * Access at: http://localhost:8000
    
    - reload=False: Disable auto-reload
      * Auto-reload watches for file changes and restarts server
      * Disabled to prevent constant restarts from .venv changes
      * In development, you might want reload=True for convenience
    """
    uvicorn.run(
        "app.app:app",      # FastAPI application
        host="0.0.0.0",     # Listen on all interfaces
        port=8000,          # Server port
        reload=False        # Disable auto-reload
    )