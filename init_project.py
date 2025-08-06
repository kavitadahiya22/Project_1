#!/usr/bin/env python3
"""
Initialization script for the pentest automation project
"""

import sys
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        return False
    print(f"✓ Python {sys.version_info.major}.{sys.version_info.minor} detected")
    return True

def create_directories():
    """Create necessary directories"""
    directories = ["reports", "logs"]
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"✓ Created/verified directory: {directory}")

def check_mongodb():
    """Check if MongoDB is accessible"""
    try:
        from app.database.mongodb import get_database
        db = get_database()
        # Try to ping the database
        db.command('ping')
        print("✓ MongoDB connection successful")
        return True
    except Exception as e:
        print(f"⚠️  MongoDB connection failed: {e}")
        print("   Make sure MongoDB is running on localhost:27017")
        return False

def check_environment_file() -> bool:
    """Check if .env file exists and has required variables"""
    env_file = Path(".env")
    if not env_file.exists():
        print("❌ .env file not found")
        return False
    
    required_vars = [
        "MONGODB_URI",
        "DB_NAME",
        "OPENAI_API_BASE",
        "OPENAI_API_KEY",
        "OPENAI_MODEL_NAME"
    ]
    
    with open(env_file) as f:
        content = f.read()
    
    missing_vars: list[str] = []
    for var in required_vars:
        if var not in content:
            missing_vars.append(var)
    
    if missing_vars:
        print(f"❌ Missing environment variables: {', '.join(missing_vars)}")
        return False
    
    print("✓ Environment file verified")
    return True

def test_tools():
    """Test if the pentest tools work correctly"""
    try:
        from app.agents.pentest_crew import execute_pentest_directly
        result = execute_pentest_directly("https://httpbin.org/get")
        if result.get("status") == "success":
            print("✓ Pentest tools working correctly")
            return True
        else:
            print(f"❌ Pentest tools failed: {result.get('error', 'Unknown error')}")
            return False
    except Exception as e:
        print(f"❌ Error testing pentest tools: {e}")
        return False

def main() -> None:
    """Run all initialization checks"""
    print("Pentest Automation Project - Initialization Check")
    print("=" * 60)
    
    checks = [
        ("Python Version", check_python_version),
        ("Environment File", check_environment_file),
        ("Create Directories", create_directories),
        ("MongoDB Connection", check_mongodb),
        ("Pentest Tools", test_tools)
    ]
    
    passed = 0
    total = len(checks)
    
    for check_name, check_func in checks:
        print(f"\nChecking {check_name}...")
        try:
            if check_func():
                passed += 1
        except Exception as e:
            print(f"❌ {check_name} failed with error: {e}")
    
    print("\n" + "=" * 60)
    print(f"Initialization Results: {passed}/{total} checks passed")
    
    if passed == total:
        print("🎉 All checks passed! The project is ready to use.")
        print("\nTo start the API server, run:")
        print("python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000")
    else:
        print("❌ Some checks failed. Please fix the issues above.")
        
        if passed >= 3:  # At least basic setup is working
            print("\n💡 You can still try running the API server, some features may work.")

if __name__ == "__main__":
    main()
