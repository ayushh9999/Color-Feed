import requests
import json

BASE_URL = "http://localhost:8000"

def test_registration():
    """Test user registration"""
    print("Testing registration...")
    payload = {
        "email": "testuser@example.com",
        "password": "Test123456!",
        "is_active": True,
        "is_superuser": False,
        "is_verified": False
    }
    
    response = requests.post(f"{BASE_URL}/auth/register", json=payload)
    print(f"Status: {response.status_code}")
    print(f"Response: {response.text}")
    
    if response.status_code == 201:
        print("✅ Registration successful!")
        return response.json()
    else:
        print("❌ Registration failed!")
        return None

def test_login(email, password):
    """Test user login"""
    print("\nTesting login...")
    data = {
        "username": email,
        "password": password
    }
    
    response = requests.post(f"{BASE_URL}/auth/jwt/login", data=data)
    print(f"Status: {response.status_code}")
    
    if response.status_code == 200:
        token_data = response.json()
        print("✅ Login successful!")
        print(f"Token: {token_data['access_token'][:50]}...")
        return token_data['access_token']
    else:
        print("❌ Login failed!")
        print(f"Response: {response.text}")
        return None

def test_feed(token):
    """Test getting the feed"""
    print("\nTesting feed...")
    headers = {"Authorization": f"Bearer {token}"}
    
    response = requests.get(f"{BASE_URL}/feed", headers=headers)
    print(f"Status: {response.status_code}")
    
    if response.status_code == 200:
        feed_data = response.json()
        print(f"✅ Feed retrieved! Posts count: {len(feed_data['posts'])}")
        return feed_data
    else:
        print("❌ Feed retrieval failed!")
        print(f"Response: {response.text}")
        return None

if __name__ == "__main__":
    print("=" * 50)
    print("API Testing Suite")
    print("=" * 50)
    
    # Test registration
    user = test_registration()
    
    if user:
        # Test login
        token = test_login("testuser@example.com", "Test123456!")
        
        if token:
            # Test feed
            test_feed(token)
    
    print("\n" + "=" * 50)
    print("Testing complete!")
    print("=" * 50)
