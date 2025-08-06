import requests
import json

# Test script to verify user-specific asset filtering

BASE_URL = "http://localhost:8000"

def test_user_filtering():
    print("Testing user-specific asset filtering...")
    
    # First, let's try to get tokens for two different users
    # You'll need to make sure these users exist in your Django admin
    
    users_to_test = [
        {"username": "prince", "password": "your_password_here"},
        {"username": "vansh", "password": "your_password_here"}
    ]
    
    print("This script requires you to:")
    print("1. Create two users 'prince' and 'vansh' in Django admin")
    print("2. Update the passwords in this script")
    print("3. Run this script to test user filtering")
    print("\nOnce users are created and logged in via frontend, each user should only see their own assets!")

if __name__ == "__main__":
    test_user_filtering()
