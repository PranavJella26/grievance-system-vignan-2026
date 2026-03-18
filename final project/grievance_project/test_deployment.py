#!/usr/bin/env python3
"""
Quick test script to verify the grievance management system works correctly.
"""

import os
import sys
import json
import requests
from pathlib import Path

def test_json_storage():
    """Test JSON file operations"""
    print("Testing JSON storage...")

    # Check if data directory exists
    data_dir = Path("data")
    if not data_dir.exists():
        print("❌ Data directory not found")
        return False

    # Check if grievances.json exists or can be created
    json_file = data_dir / "grievances.json"
    try:
        if not json_file.exists():
            # Create empty JSON file
            with open(json_file, 'w') as f:
                json.dump([], f)
            print("✅ Created grievances.json")
        else:
            # Try to read existing file
            with open(json_file, 'r') as f:
                data = json.load(f)
            print(f"✅ JSON file exists with {len(data)} records")
    except Exception as e:
        print(f"❌ JSON storage error: {e}")
        return False

    return True

def test_ml_model():
    """Test ML model loading"""
    print("Testing ML model...")

    try:
        from model.predict import predict_category
        # Test with sample text
        result = predict_category("The roads are in bad condition")
        if result and 'category' in result:
            print(f"✅ ML model working - predicted: {result['category']}")
            return True
        else:
            print("❌ ML model prediction failed")
            return False
    except Exception as e:
        print(f"❌ ML model error: {e}")
        return False

def test_flask_app():
    """Test Flask app imports"""
    print("Testing Flask app...")

    try:
        sys.path.append('backend')
        import app
        print("✅ Flask app imports successfully")
        return True
    except Exception as e:
        print(f"❌ Flask app error: {e}")
        return False

def main():
    print("🚀 Grievance Management System - Pre-deployment Test")
    print("=" * 50)

    tests = [
        test_json_storage,
        test_ml_model,
        test_flask_app
    ]

    passed = 0
    total = len(tests)

    for test in tests:
        if test():
            passed += 1
        print()

    print("=" * 50)
    if passed == total:
        print(f"✅ All tests passed ({passed}/{total})")
        print("🎉 Ready for deployment!")
        return 0
    else:
        print(f"❌ {total - passed} test(s) failed")
        print("🔧 Please fix the issues before deploying")
        return 1

if __name__ == "__main__":
    sys.exit(main())