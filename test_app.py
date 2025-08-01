#!/usr/bin/env python3
"""
Simple test script to verify Flask app works
"""

import requests
import time
import subprocess
import sys
import os

def test_flask_app():
    """Test if Flask app is accessible"""
    try:
        # Try to connect to the app
        response = requests.get('http://localhost:5000', timeout=5)
        if response.status_code == 200:
            print("✅ SUCCESS: Flask app is running and accessible!")
            print(f"Response: {response.text[:100]}...")
            return True
        else:
            print(f"❌ ERROR: Flask app returned status {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ ERROR: Cannot connect to Flask app")
        return False
    except Exception as e:
        print(f"❌ ERROR: {e}")
        return False

if __name__ == "__main__":
    print("Testing Flask application...")
    test_flask_app() 