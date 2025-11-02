"""
PhotoShare - Frontend Application
==================================
This is the Streamlit frontend for the PhotoShare social media app.

Features:
- User authentication (login/register)
- Photo and video upload
- Feed view with all posts
- Post deletion
- User profile in sidebar
- Colorful, cheerful UI design

Tech Stack:
- Streamlit: Web framework for Python
- Requests: HTTP client for API calls
- Base64: For encoding images
- URLparse: For URL manipulation

API Backend: http://localhost:8000
Frontend Port: 8501
"""

# ============================================================================
# IMPORTS
# ============================================================================
import streamlit as st  # Web framework for building the UI
import requests         # For making HTTP requests to the backend API
import base64          # For encoding images in HTML
import urllib.parse    # For URL encoding/decoding

# ============================================================================
# PAGE CONFIGURATION
# ============================================================================
# Configure the Streamlit page before any other Streamlit commands
st.set_page_config(
    page_title="PhotoShare - Social Media",  # Browser tab title
    page_icon="📸",                           # Browser tab icon (emoji)
    layout="wide",                            # Use full width of browser
    initial_sidebar_state="expanded"          # Sidebar starts open
)

# ============================================================================
# CUSTOM CSS STYLING
# ============================================================================
# This CSS creates the colorful, cheerful design for the entire app
# CSS is injected into the Streamlit page using st.markdown with unsafe_allow_html=True
st.markdown("""
    <style>
    /* Main background gradient - Light, Bright and Cheerful */
    .main {
        background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%);
        animation: gradientShift 15s ease infinite;
    }
    
    @keyframes gradientShift {
        0% { background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%); }
        20% { background: linear-gradient(135deg, #ff9a9e 0%, #fecfef 100%); }
        40% { background: linear-gradient(135deg, #a18cd1 0%, #fbc2eb 100%); }
        60% { background: linear-gradient(135deg, #fad0c4 0%, #ffd1ff 100%); }
        80% { background: linear-gradient(135deg, #ffeaa7 0%, #fdcb6e 100%); }
        100% { background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%); }
    }
    
    /* Sidebar styling - Light and Cheerful */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #ffeaa7 0%, #fdcb6e 50%, #fab1a0 100%);
    }
    
    /* Card-like containers */
    .stMarkdown {
        background-color: rgba(255, 255, 255, 0.15);
        border-radius: 10px;
        padding: 10px;
    }
    
    /* Button styling - Bright and Fun */
    .stButton>button {
        width: 100%;
        border-radius: 25px;
        height: 3em;
        font-weight: bold;
        background: linear-gradient(90deg, #f093fb 0%, #f5576c 100%);
        border: none;
        transition: all 0.3s ease;
        color: white;
        box-shadow: 0 4px 15px rgba(245, 87, 108, 0.4);
    }
    
    .stButton>button:hover {
        transform: translateY(-3px) scale(1.02);
        box-shadow: 0 8px 25px rgba(245, 87, 108, 0.6);
        background: linear-gradient(90deg, #f5576c 0%, #f093fb 100%);
    }
    
    /* Input fields - Bright and Inviting */
    .stTextInput>div>div>input, .stTextArea>div>div>textarea {
        border-radius: 15px;
        border: 3px solid #ffd93d;
        background-color: rgba(255, 255, 255, 0.95);
        transition: all 0.3s ease;
    }
    
    .stTextInput>div>div>input:focus, .stTextArea>div>div>textarea:focus {
        border-color: #ff6b6b;
        box-shadow: 0 0 20px rgba(255, 107, 107, 0.3);
    }
    
    /* Headers - Bright and Bold */
    h1, h2, h3 {
        color: #2d3436;
        text-shadow: 2px 2px 4px rgba(255,255,255,0.8);
        font-weight: 900;
    }
    
    /* File uploader - Fun Colors */
    [data-testid="stFileUploader"] {
        background: linear-gradient(135deg, rgba(255, 217, 61, 0.2) 0%, rgba(67, 233, 123, 0.2) 100%);
        border-radius: 20px;
        padding: 25px;
        border: 3px dashed #43e97b;
        transition: all 0.3s ease;
    }
    
    [data-testid="stFileUploader"]:hover {
        border-color: #38f9d7;
        background: linear-gradient(135deg, rgba(67, 233, 123, 0.3) 0%, rgba(56, 249, 215, 0.3) 100%);
    }
    
    /* Sidebar text */
    .sidebar .sidebar-content {
        color: #ffffff;
    }
    
    /* Post cards */
    .post-card {
        background: rgba(255, 255, 255, 0.95);
        border-radius: 15px;
        padding: 20px;
        margin: 15px 0;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    
    /* Success messages - Bright Green */
    .stSuccess {
        background: linear-gradient(90deg, rgba(67, 233, 123, 0.4) 0%, rgba(56, 249, 215, 0.4) 100%);
        border-radius: 15px;
        border-left: 5px solid #43e97b;
    }
    
    /* Error messages - Bright Red */
    .stError {
        background: linear-gradient(90deg, rgba(255, 107, 107, 0.4) 0%, rgba(245, 87, 108, 0.4) 100%);
        border-radius: 15px;
        border-left: 5px solid #ff6b6b;
    }
    
    /* Info messages - Bright Blue */
    .stInfo {
        background: linear-gradient(90deg, rgba(79, 172, 254, 0.4) 0%, rgba(0, 242, 254, 0.4) 100%);
        border-radius: 15px;
        border-left: 5px solid #4facfe;
    }
    
    /* Radio buttons - Colorful */
    .stRadio > label {
        color: #2d3436 !important;
        font-weight: 700;
        text-shadow: 1px 1px 2px rgba(255,255,255,0.8);
    }
    
    /* Spinner - Colorful */
    .stSpinner > div {
        border-top-color: #ffd93d !important;
    }
    </style>
""", unsafe_allow_html=True)

# ============================================================================
# SESSION STATE INITIALIZATION
# ============================================================================
# Streamlit session state persists data across page reruns
# We use it to store authentication information

# Store JWT authentication token
if 'token' not in st.session_state:
    st.session_state.token = None  # None = user not logged in

# Store user information (email, id, etc.)
if 'user' not in st.session_state:
    st.session_state.user = None   # None = user not logged in


# ============================================================================
# UTILITY FUNCTIONS
# ============================================================================
def get_headers():
    """
    Get Authorization Headers
    -------------------------
    Creates HTTP headers with JWT token for authenticated API requests.
    
    Returns:
        dict: Headers with Bearer token if logged in, empty dict otherwise
        
    Usage:
        response = requests.get("http://localhost:8000/feed", headers=get_headers())
    """
    if st.session_state.token:
        # Include JWT token in Authorization header
        # Format: "Bearer <token>"
        return {"Authorization": f"Bearer {st.session_state.token}"}
    return {}  # No token = no authentication header


# ============================================================================
# LOGIN PAGE
# ============================================================================
def login_page():
    """
    Login/Registration Page
    ------------------------
    Displays the login and signup form when user is not authenticated.
    
    Features:
    - Login with email and password
    - Sign up (create new account)
    - Colorful gradient design with floating animations
    - Feature highlights (Photos, Videos, Connect)
    
    API Endpoints Used:
    - POST /auth/jwt/login: Login with credentials
    - POST /auth/register: Create new account
    - GET /users/me: Get current user info
    """
    
    # ========================================
    # Logo and Header Section
    # ========================================
    # Create 3 columns with center column wider (ratio 1:2:1)
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:  # Center column
        st.markdown("""
            <div style='text-align: center; padding: 30px 0;'>
                <div style='background: linear-gradient(135deg, #e17055 0%, #fdcb6e 50%, #00b894 100%);
                            -webkit-background-clip: text; -webkit-text-fill-color: transparent;
                            font-size: 4.5em; font-weight: 900; margin: 0; animation: float 3s ease-in-out infinite;'>
                    📸 PhotoShare
                </div>
                <p style='font-size: 1.4em; color: #2d3436; margin-top: 15px; font-weight: 700;
                           text-shadow: 1px 1px 3px rgba(255,255,255,0.8);'>
                    🌈 Share your colorful moments with the world! ✨
                </p>
            </div>
            <style>
                @keyframes float {
                    0%, 100% { transform: translateY(0px); }
                    50% { transform: translateY(-10px); }
                }
            </style>
        """, unsafe_allow_html=True)
    
    # ========================================
    # Login Form Section
    # ========================================
    # Create centered login form with rainbow border
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:  # Center column
        st.markdown("""
            <div style='background: rgba(255, 255, 255, 0.95);
                        border: 5px solid transparent;
                        border-image: linear-gradient(135deg, #e17055, #fdcb6e, #00b894, #0984e3) 1;
                        padding: 40px; border-radius: 25px;
                        box-shadow: 0 15px 50px rgba(0,0,0,0.15);'>
        """, unsafe_allow_html=True)
        
        st.markdown("""
            <h3 style='text-align: center; 
                       background: linear-gradient(90deg, #e17055, #fdcb6e, #00b894);
                       -webkit-background-clip: text; -webkit-text-fill-color: transparent;
                       margin-bottom: 30px; font-size: 2.2em; font-weight: 900;'>
                Welcome Back! 👋
            </h3>
        """, unsafe_allow_html=True)
        
        # Email input field
        email = st.text_input(
            "📧 Email Address",
            placeholder="Enter your email",
            key="login_email"
        )
        
        # Password input field (text is hidden)
        password = st.text_input(
            "🔒 Password",
            type="password",               # Hide password characters
            placeholder="Enter your password",
            key="login_password"
        )
        
        st.markdown("<br>", unsafe_allow_html=True)  # Add spacing

        # ========================================
        # Login and Signup Buttons
        # ========================================
        # Only show buttons if both email and password are filled
        if email and password:
            col_btn1, col_btn2 = st.columns(2)

            # Login button (left column)
            with col_btn1:
                if st.button("🚀 Login", type="primary", use_container_width=True):
                    with st.spinner("Logging in..."):
                        # ========================================
                        # Step 1: Login with email and password
                        # ========================================
                        # FastAPI Users expects "username" field (even though it's an email)
                        login_data = {"username": email, "password": password}
                        response = requests.post(
                            "http://localhost:8000/auth/jwt/login",
                            data=login_data  # Form data (not JSON)
                        )

                        if response.status_code == 200:
                            # Login successful - extract JWT token
                            token_data = response.json()
                            st.session_state.token = token_data["access_token"]

                            # ========================================
                            # Step 2: Get user information
                            # ========================================
                            user_response = requests.get(
                                "http://localhost:8000/users/me",
                                headers=get_headers()  # Include auth token
                            )
                            
                            if user_response.status_code == 200:
                                # Store user data in session
                                st.session_state.user = user_response.json()
                                st.success("✅ Login successful!")
                                st.rerun()  # Refresh page to show logged-in view
                            else:
                                st.error("❌ Failed to get user info")
                        else:
                            # Login failed - show error
                            st.error("❌ Invalid email or password!")

            # Sign Up button (right column)
            with col_btn2:
                if st.button("✨ Sign Up", type="secondary", use_container_width=True):
                    with st.spinner("Creating account..."):
                        # ========================================
                        # Register new user account
                        # ========================================
                        signup_data = {"email": email, "password": password}
                        response = requests.post(
                            "http://localhost:8000/auth/register",
                            json=signup_data  # Send as JSON
                        )

                        if response.status_code == 201:
                            # Registration successful
                            st.success("🎉 Account created! Click Login now.")
                        else:
                            # Registration failed - show error message
                            error_detail = response.json().get("detail", "Registration failed")
                            st.error(f"❌ {error_detail}")
        else:
            # Show info message if email or password is empty
            st.info("👆 Enter your email and password above to get started")
        
        st.markdown("</div>", unsafe_allow_html=True)  # Close form div
        
        # ========================================
        # Feature Highlights Section
        # ========================================
        # Show 3 colorful cards highlighting app features
        st.markdown("<br><br>", unsafe_allow_html=True)
        feat_col1, feat_col2, feat_col3 = st.columns(3)
        
        with feat_col1:
            st.markdown("""
                <div style='text-align: center; padding: 30px; 
                            background: linear-gradient(135deg, #fdcb6e 0%, #ffeaa7 100%);
                            border-radius: 25px; box-shadow: 0 8px 25px rgba(253,203,110,0.5);
                            transform: translateY(0); transition: all 0.3s ease;'>
                    <h2 style='margin: 0; font-size: 3.5em;'>📷</h2>
                    <p style='color: #2d3436; font-weight: 800; margin: 10px 0 0 0; font-size: 1.1em;'>Share Photos</p>
                </div>
            """, unsafe_allow_html=True)
        
        with feat_col2:
            st.markdown("""
                <div style='text-align: center; padding: 30px; 
                            background: linear-gradient(135deg, #fab1a0 0%, #ff7675 100%);
                            border-radius: 25px; box-shadow: 0 8px 25px rgba(250,177,160,0.5);
                            transform: translateY(0); transition: all 0.3s ease;'>
                    <h2 style='margin: 0; font-size: 3.5em;'>🎥</h2>
                    <p style='color: #2d3436; font-weight: 800; margin: 10px 0 0 0; font-size: 1.1em;'>Upload Videos</p>
                </div>
            """, unsafe_allow_html=True)
        
        with feat_col3:
            st.markdown("""
                <div style='text-align: center; padding: 30px; 
                            background: linear-gradient(135deg, #74b9ff 0%, #a29bfe 100%);
                            border-radius: 25px; box-shadow: 0 8px 25px rgba(116,185,255,0.5);
                            transform: translateY(0); transition: all 0.3s ease;'>
                    <h2 style='margin: 0; font-size: 3.5em;'>🌟</h2>
                    <p style='color: #2d3436; font-weight: 800; margin: 10px 0 0 0; font-size: 1.1em;'>Connect</p>
                </div>
            """, unsafe_allow_html=True)


# ============================================================================
# UPLOAD PAGE
# ============================================================================
def upload_page():
    """
    Upload Page
    -----------
    Allows authenticated users to upload photos or videos with captions.
    
    Features:
    - File upload (images and videos)
    - Caption input
    - File preview
    - Upload progress indicator
    
    API Endpoint Used:
    - POST /upload: Upload file and caption
    """
    
    # ========================================
    # Page Header
    # ========================================
    st.markdown("""
        <div style='text-align: center; padding: 20px;'>
            <h1 style='background: linear-gradient(90deg, #fdcb6e, #fab1a0, #74b9ff);
                       -webkit-background-clip: text; -webkit-text-fill-color: transparent;
                       font-size: 3.5em; font-weight: 900;'>📸 Share Your Moment</h1>
            <p style='color: #2d3436; font-size: 1.4em; font-weight: 700; 
                      text-shadow: 1px 1px 3px rgba(255,255,255,0.8);'>
                🎨 Upload a colorful photo or video to share with everyone! 🚀
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    # ========================================
    # Upload Form
    # ========================================
    # Create centered upload container
    col1, col2, col3 = st.columns([1, 3, 1])
    with col2:  # Center column
        st.markdown("""
            <div style='background: rgba(255, 255, 255, 0.95);
                        padding: 40px; border-radius: 25px; 
                        box-shadow: 0 20px 60px rgba(0,0,0,0.15);
                        border: 5px solid transparent;
                        border-image: linear-gradient(135deg, #fdcb6e, #fab1a0, #74b9ff, #55efc4) 1;'>
        """, unsafe_allow_html=True)
        
        # File uploader widget
        uploaded_file = st.file_uploader(
            "📁 Choose your media file",
            type=['png', 'jpg', 'jpeg', 'mp4', 'avi', 'mov', 'mkv', 'webm'],  # Allowed file types
            help="Supported formats: Images (PNG, JPG, JPEG) and Videos (MP4, AVI, MOV, MKV, WEBM)"
        )
        
        # Caption text area
        caption = st.text_area(
            "✍️ Add a caption",
            placeholder="What's on your mind? Share your thoughts...",
            height=120,  # Text area height in pixels
            help="Tell everyone about this moment!"
        )
        
        # ========================================
        # File Preview and Upload
        # ========================================
        # Only show preview and upload button if file is selected
        if uploaded_file:
            st.markdown("<br>", unsafe_allow_html=True)
            
            # Preview section header
            st.markdown("""
                <h4 style='background: linear-gradient(90deg, #fab1a0, #74b9ff);
                           -webkit-background-clip: text; -webkit-text-fill-color: transparent;
                           font-weight: 900; font-size: 1.6em;'>
                    📋 Preview
                </h4>
            """, unsafe_allow_html=True)
            
            # Show preview based on file type
            if uploaded_file.type.startswith('image'):
                # Display image preview
                st.image(uploaded_file, use_container_width=True, caption="Your photo preview")
            else:
                # Display video preview
                st.video(uploaded_file)
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            # Center the upload button
            col_a, col_b, col_c = st.columns([1, 2, 1])
            with col_b:
                if st.button("🚀 Share Now", type="primary", use_container_width=True):
                    with st.spinner("✨ Uploading your content..."):
                        # ========================================
                        # Upload file to backend
                        # ========================================
                        # Prepare file data for multipart/form-data upload
                        files = {
                            "file": (
                                uploaded_file.name,        # Filename
                                uploaded_file.getvalue(),  # File content (bytes)
                                uploaded_file.type         # MIME type
                            )
                        }
                        # Prepare form data
                        data = {"caption": caption}
                        
                        # Send POST request to upload endpoint
                        response = requests.post(
                            "http://localhost:8000/upload",
                            files=files,              # File data
                            data=data,                # Form data
                            headers=get_headers()     # Auth token
                        )

                        if response.status_code == 200:
                            # Upload successful
                            st.success("🎉 Posted successfully! Check your feed!")
                            st.balloons()  # Show celebration animation
                            st.rerun()     # Refresh page
                        else:
                            # Upload failed
                            st.error("❌ Upload failed! Please try again.")
        else:
            # No file selected yet
            st.info("👆 Choose a file to get started")
        
        st.markdown("</div>", unsafe_allow_html=True)  # Close container div


# ============================================================================
# IMAGE TRANSFORMATION HELPER FUNCTIONS
# ============================================================================
def encode_text_for_overlay(text):
    """
    Encode Text for ImageKit Overlay
    ---------------------------------
    Converts text to base64 and then URL encodes it for ImageKit text overlays.
    
    ImageKit requires text overlays to be:
    1. Base64 encoded
    2. URL encoded
    
    Args:
        text: The text to encode
    
    Returns:
        str: Encoded text ready for ImageKit URL, empty string if no text
    """
    if not text:
        return ""
    
    # Step 1: Base64 encode the text
    base64_text = base64.b64encode(text.encode('utf-8')).decode('utf-8')
    
    # Step 2: URL encode the result
    return urllib.parse.quote(base64_text)


def create_transformed_url(original_url, transformation_params, caption=None):
    """
    Create Transformed ImageKit URL
    --------------------------------
    Adds transformation parameters to an ImageKit URL.
    Can optionally add text overlay with caption.
    
    Args:
        original_url: Original ImageKit CDN URL
        transformation_params: ImageKit transformation string (e.g., "w-400,h-300")
        caption: Optional text to overlay on image
    
    Returns:
        str: Transformed URL with parameters
    
    Example:
        Original: https://ik.imagekit.io/your_id/file.jpg
        Transformed: https://ik.imagekit.io/your_id/tr:w-400,h-300/file.jpg
    """
    # If caption provided, create text overlay transformation
    if caption:
        encoded_caption = encode_text_for_overlay(caption)
        # Text overlay parameters:
        # - ie: encoded text
        # - ly-N20: position 20px from bottom
        # - lx-20: position 20px from left
        # - fs-100: font size 100
        # - co-white: white text color
        # - bg-000000A0: semi-transparent black background
        text_overlay = f"l-text,ie-{encoded_caption},ly-N20,lx-20,fs-100,co-white,bg-000000A0,l-end"
        transformation_params = text_overlay

    # If no transformations, return original URL
    if not transformation_params:
        return original_url

    # Parse URL parts
    parts = original_url.split("/")
    imagekit_id = parts[3]              # ImageKit account ID
    file_path = "/".join(parts[4:])     # File path after ID
    base_url = "/".join(parts[:4])      # Base URL (up to ID)
    
    # Rebuild URL with transformation parameters
    # Format: https://ik.imagekit.io/{id}/tr:{params}/{file_path}
    return f"{base_url}/tr:{transformation_params}/{file_path}"


# ============================================================================
# FEED PAGE
# ============================================================================
def feed_page():
    """
    Feed Page
    ---------
    Displays all posts from all users in chronological order (newest first).
    
    Features:
    - View all photos and videos
    - See captions and user emails
    - Delete your own posts
    - Infinite scroll (all posts loaded at once)
    
    API Endpoint Used:
    - GET /feed: Fetch all posts
    - DELETE /posts/{post_id}: Delete a post
    """
    
    # ========================================
    # Page Header
    # ========================================
    st.markdown("""
        <div style='text-align: center; padding: 20px;'>
            <h1 style='background: linear-gradient(90deg, #55efc4, #74b9ff, #fdcb6e);
                       -webkit-background-clip: text; -webkit-text-fill-color: transparent;
                       font-size: 3.5em; font-weight: 900;'>🏠 Your Feed</h1>
            <p style='color: #2d3436; font-size: 1.4em; font-weight: 700; 
                      text-shadow: 1px 1px 3px rgba(255,255,255,0.8);'>
                🎉 Discover what's happening around you! 🌈
            </p>
        </div>
    """, unsafe_allow_html=True)

    # ========================================
    # Fetch Posts from Backend
    # ========================================
    response = requests.get(
        "http://localhost:8000/feed",
        headers=get_headers()  # Include auth token
    )
    
    if response.status_code == 200:
        # Successfully fetched posts
        posts = response.json()["posts"]

        # ========================================
        # Empty State - No Posts Yet
        # ========================================
        if not posts:
            st.markdown("""
                <div style='text-align: center; padding: 60px; 
                            background: linear-gradient(135deg, #ffeaa7, #fdcb6e);
                            border-radius: 30px; margin: 40px;
                            border: 4px dashed #e17055;
                            box-shadow: 0 15px 50px rgba(0,0,0,0.15);'>
                    <h2 style='color: #2d3436; font-size: 2.8em; font-weight: 900;'>📭 No posts yet!</h2>
                    <p style='color: #2d3436; font-size: 1.4em; font-weight: 700;'>
                        ✨ Be the first to share something amazing! 🎨
                    </p>
                </div>
            """, unsafe_allow_html=True)
            return

        # ========================================
        # Display Posts
        # ========================================
        # Define colorful border colors for posts (cycles through)
        colors = ['#fdcb6e', '#fab1a0', '#74b9ff', '#55efc4', '#a29bfe']
        
        # Loop through each post and display it
        for i, post in enumerate(posts):
            # Pick a color for this post (cycles through colors list)
            color = colors[i % len(colors)]
            
            # Post card container with colorful border
            st.markdown(f"""
                <div style='background: rgba(255, 255, 255, 0.98);
                            border: 5px solid {color};
                            border-radius: 25px; padding: 30px; 
                            margin: 25px 0; box-shadow: 0 15px 50px rgba(0,0,0,0.12);
                            transition: transform 0.3s ease;'>
            """, unsafe_allow_html=True)
            
            # ========================================
            # Post Header: User Info and Delete Button
            # ========================================
            # Create two columns: wide for user info, narrow for delete button
            col1, col2 = st.columns([5, 1])
            
            # Left column: User info
            with col1:
                st.markdown(f"""
                    <div style='display: flex; align-items: center; margin-bottom: 15px;'>
                        <div style='background: linear-gradient(135deg, {color} 0%, {colors[(i+1) % len(colors)]} 100%);
                                    width: 50px; height: 50px; border-radius: 50%;
                                    display: flex; align-items: center; justify-content: center;
                                    margin-right: 15px; font-size: 1.8em;
                                    box-shadow: 0 4px 15px rgba(0,0,0,0.2);'>
                            👤
                        </div>
                        <div>
                            <p style='margin: 0; font-weight: 800; color: #2d3748; font-size: 1.2em;'>
                                {post['email'].split('@')[0]}
                            </p>
                            <p style='margin: 0; color: #718096; font-size: 0.95em; font-weight: 600;'>
                                📅 {post['created_at'][:10]}
                            </p>
                        </div>
                    </div>
                """, unsafe_allow_html=True)
            
            # Right column: Delete button (only if user owns this post)
            with col2:
                if post.get('is_owner', False):  # Check if current user owns this post
                    # Delete button
                    if st.button("🗑️", key=f"delete_{post['id']}", help="Delete this post"):
                        with st.spinner("Deleting..."):
                            # Send DELETE request to backend
                            response = requests.delete(
                                f"http://localhost:8000/posts/{post['id']}",
                                headers=get_headers()  # Include auth token
                            )
                            
                            if response.status_code == 200:
                                st.success("✅ Post deleted!")
                                st.rerun()  # Refresh page to update feed
                            else:
                                st.error("❌ Failed to delete post!")

            # ========================================
            # Post Caption
            # ========================================
            caption = post.get('caption', '')
            
            # Display caption if it exists
            if caption:
                st.markdown(f"""
                    <div style='background: linear-gradient(90deg, rgba(255,217,61,0.2) 0%, rgba(67,233,123,0.2) 100%);
                                padding: 18px; border-radius: 15px; margin-bottom: 15px;
                                border-left: 5px solid {color};
                                box-shadow: 0 3px 10px rgba(0,0,0,0.1);'>
                        <p style='margin: 0; color: #2d3748; font-size: 1.1em; line-height: 1.6; font-weight: 500;'>
                            💭 {caption}
                        </p>
                    </div>
                """, unsafe_allow_html=True)
            
            # ========================================
            # Post Media (Image or Video)
            # ========================================
            # Display the photo or video
            if post['file_type'] == 'image':
                # Create ImageKit URL without transformations
                uniform_url = create_transformed_url(post['url'], "", "")
                st.image(uniform_url, use_container_width=True, caption="")
            else:
                # For videos, apply ImageKit transformations:
                # - w-400: width 400px
                # - h-200: height 200px
                # - cm-pad_resize: resize with padding
                # - bg-blurred: blurred background for padding
                uniform_video_url = create_transformed_url(
                    post['url'],
                    "w-400,h-200,cm-pad_resize,bg-blurred"
                )
                st.video(uniform_video_url)
            
            st.markdown("</div>", unsafe_allow_html=True)  # Close post card
            st.markdown("<br>", unsafe_allow_html=True)    # Spacing between posts
    else:
        # Failed to fetch feed
        st.error("❌ Failed to load feed. Please try again.")


# ============================================================================
# MAIN APPLICATION LOGIC
# ============================================================================
# Route to different pages based on authentication status

# Check if user is logged in
if st.session_state.user is None:
    # User not logged in - show login/registration page
    login_page()
else:
    # ========================================
    # User is logged in - show sidebar and main content
    # ========================================
    
    # ========================================
    # SIDEBAR - Navigation and Profile
    # ========================================
    with st.sidebar:
        st.markdown("""
            <div style='text-align: center; padding: 20px 0;'>
                <h2 style='color: #2d3436; margin: 0; font-size: 2.2em; font-weight: 900;
                           text-shadow: 1px 1px 3px rgba(255,255,255,0.8);'>
                    📸 PhotoShare
                </h2>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("---")  # Horizontal line
        
        # ========================================
        # User Profile Section
        # ========================================
        # Extract user information
        user_email = st.session_state.user['email']
        username = user_email.split('@')[0]  # Get part before @
        
        st.markdown(f"""
            <div style='background: linear-gradient(135deg, #ffeaa7 0%, #fdcb6e 100%);
                        padding: 25px; border-radius: 25px; 
                        text-align: center; margin-bottom: 20px;
                        border: 3px solid #e17055;
                        box-shadow: 0 8px 30px rgba(0,0,0,0.15);'>
                <div style='background: linear-gradient(135deg, #e17055 0%, #fab1a0 100%);
                            width: 90px; height: 90px; border-radius: 50%;
                            display: flex; align-items: center; justify-content: center;
                            margin: 0 auto 15px; font-size: 3em;
                            box-shadow: 0 5px 20px rgba(0,0,0,0.2);'>
                    👤
                </div>
                <h3 style='color: #2d3436; margin: 10px 0 5px 0; font-weight: 900; font-size: 1.4em;'>
                    Welcome back!
                </h3>
                <p style='color: #2d3436; margin: 0; font-size: 1.1em; font-weight: 700;'>{username}</p>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("---")  # Horizontal line
        
        # ========================================
        # Navigation Menu
        # ========================================
        st.markdown(
            "<h4 style='color: #2d3436; margin-bottom: 15px; font-weight: 800;'>📍 Navigation</h4>",
            unsafe_allow_html=True
        )
        
        # Radio buttons for page selection
        page = st.radio(
            "Go to:",
            ["🏠 Feed", "📸 Upload"],  # Available pages
            label_visibility="collapsed"  # Hide the "Go to:" label
        )
        
        st.markdown("---")  # Horizontal line
        
        # ========================================
        # User Stats Section (Placeholder)
        # ========================================
        st.markdown("""
            <div style='background: linear-gradient(135deg, #74b9ff 0%, #a29bfe 100%);
                        padding: 22px; border-radius: 20px; margin: 15px 0;
                        border: 3px solid #0984e3;
                        box-shadow: 0 8px 30px rgba(0,0,0,0.15);'>
                <h4 style='color: #2d3436; margin: 0 0 12px 0; font-weight: 900; font-size: 1.3em;'>📊 Your Stats</h4>
                <p style='color: #2d3436; margin: 8px 0; font-weight: 700;'>🖼️ Posts: Coming soon</p>
                <p style='color: #2d3436; margin: 8px 0; font-weight: 700;'>👥 Following: Coming soon</p>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("---")  # Horizontal line
        
        # ========================================
        # Logout Button
        # ========================================
        if st.button("🚪 Logout", use_container_width=True, type="secondary"):
            # Clear session state (logout)
            st.session_state.user = None   # Remove user data
            st.session_state.token = None  # Remove JWT token
            st.success("✅ Logged out successfully!")
            st.rerun()  # Refresh page to show login screen
        
        # ========================================
        # Footer
        # ========================================
        st.markdown("""
            <div style='position: fixed; bottom: 20px; text-align: center; color: #2d3436;'>
                <p style='font-size: 0.85em; margin: 0; font-weight: 600;'>PhotoShare © 2025 🌈</p>
            </div>
        """, unsafe_allow_html=True)

    # ========================================
    # Main Content Area - Route to Selected Page
    # ========================================
    # Display different pages based on sidebar selection
    if page == "🏠 Feed":
        # Show feed page (view all posts)
        feed_page()
    else:
        # Show upload page (create new post)
        upload_page()
