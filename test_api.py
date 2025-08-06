#!/usr/bin/env python3
"""
Test script to verify the pentest API functionality
"""

import requests
import json
import time
import sys

def test_health_check():
    """Test the health check endpoint"""
    try:
        response = requests.get("http://127.0.0.1:8000/health")
        if response.status_code == 200:
            print("✓ Health check passed")
            return True
        else:
            print(f"✗ Health check failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Health check error: {e}")
        return False

def test_direct_execution():
    """Test the direct execution endpoint"""
    try:
        response = requests.post(
            "http://127.0.0.1:8000/test-direct",
            params={"target_url": "https://httpbin.org/get"}
        )
        if response.status_code == 200:
            print("✓ Direct execution test passed")
            result = response.json()
            print(f"  - Status: {result.get('status')}")
            if result.get('results'):
                print(f"  - Scan completed successfully")
            return True
        else:
            print(f"✗ Direct execution test failed: {response.status_code}")
            print(f"  Response: {response.text}")
            return False
    except Exception as e:
        print(f"✗ Direct execution test error: {e}")
        return False

def test_full_pentest():
    """Test the full pentest endpoint"""
    try:
        response = requests.post(
            "http://127.0.0.1:8000/invoke-pentest",
            params={"target_url": "https://httpbin.org/get"},
            timeout=60
        )
        if response.status_code == 200:
            print("✓ Full pentest test passed")
            result = response.json()
            print(f"  - Status: {result.get('status')}")
            if result.get('report_path'):
                print(f"  - Report generated: {result.get('report_path')}")
            return True
        else:
            print(f"✗ Full pentest test failed: {response.status_code}")
            print(f"  Response: {response.text}")
            return False
    except Exception as e:
        print(f"✗ Full pentest test error: {e}")
        return False

def main():
    """Run all tests"""
    print("Running API Tests...")
    print("=" * 50)
    
    tests = [
        ("Health Check", test_health_check),
        ("Direct Execution", test_direct_execution),
        ("Full Pentest", test_full_pentest)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\nTesting {test_name}...")
        if test_func():
            passed += 1
        time.sleep(1)  # Brief pause between tests
    
    print("\n" + "=" * 50)
    print(f"Tests Results: {passed}/{total} passed")
    
    if passed == total:
        print("🎉 All tests passed!")
        sys.exit(0)
    else:
        print("❌ Some tests failed!")
        sys.exit(1)

if __name__ == "__main__":
    main()
