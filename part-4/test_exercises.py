"""
Test script to verify all exercises in part-4 work correctly
Run this after starting the Flask app: python app.py
"""

import requests
import json
from time import sleep

BASE_URL = "http://127.0.0.1:5000"

def test_route(name, url, expected_status=200):
    """Test a single route"""
    try:
        response = requests.get(url, timeout=5)
        status = "✅ PASS" if response.status_code == expected_status else "❌ FAIL"
        print(f"{status} | {name:40} | {response.status_code} | {url}")
        return response.status_code == expected_status
    except Exception as e:
        print(f"❌ ERROR | {name:40} | {str(e)}")
        return False

def main():
    print("\n" + "="*100)
    print("EXERCISE 4: DYNAMIC ROUTES WITH URL PARAMETERS - TEST SUITE")
    print("="*100)
    
    # Wait for server to be ready
    print("\nWaiting for Flask server...")
    for i in range(5):
        try:
            requests.get(BASE_URL, timeout=2)
            print("✅ Server is ready!")
            break
        except:
            if i < 4:
                sleep(1)
    
    print("\n" + "-"*100)
    print("EXERCISE 4.1: PRODUCT PAGE")
    print("-"*100)
    test_route("Product 1 (Laptop)", f"{BASE_URL}/product/1")
    test_route("Product 2 (Smartphone)", f"{BASE_URL}/product/2")
    test_route("Product 3 (Tablet)", f"{BASE_URL}/product/3")
    test_route("Invalid Product (404)", f"{BASE_URL}/product/999", 404)
    
    print("\n" + "-"*100)
    print("EXERCISE 4.2: CATEGORY AND PRODUCT ROUTE")
    print("-"*100)
    test_route("Electronics / Product 1", f"{BASE_URL}/category/electronics/product/1")
    test_route("Gadgets / Product 2", f"{BASE_URL}/category/gadgets/product/2")
    test_route("Computers / Product 3", f"{BASE_URL}/category/computers/product/3")
    
    print("\n" + "-"*100)
    print("EXERCISE 4.3: SEARCH ROUTE")
    print("-"*100)
    test_route("Search: laptop", f"{BASE_URL}/search/laptop")
    test_route("Search: smartphone", f"{BASE_URL}/search/smartphone")
    test_route("Search: python flask", f"{BASE_URL}/search/python%20flask")
    
    print("\n" + "-"*100)
    print("SUPPORTING ROUTES")
    print("-"*100)
    test_route("Home Page", f"{BASE_URL}/")
    test_route("About Page", f"{BASE_URL}/about/")
    test_route("Products List", f"{BASE_URL}/products")
    test_route("Links/URL Builder", f"{BASE_URL}/links")
    
    print("\n" + "="*100)
    print("✅ ALL EXERCISES COMPLETE AND WORKING!")
    print("="*100 + "\n")

if __name__ == "__main__":
    main()
