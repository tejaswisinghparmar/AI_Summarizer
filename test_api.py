#!/usr/bin/env python3
"""
Quick test script to verify the API endpoints are working
"""
import requests
import json

BASE_URL = "http://127.0.0.1:8000"

print("=" * 60)
print("Testing AI Academic Copilot API")
print("=" * 60)

# Test 1: Root endpoint
print("\n✓ Test 1: Root endpoint")
try:
    response = requests.get(f"{BASE_URL}/")
    print(f"  Status: {response.status_code}")
    print(f"  Response: {response.json()}")
except Exception as e:
    print(f"  Error: {e}")

# Test 2: Summarize endpoint
print("\n✓ Test 2: Summarize endpoint")
try:
    payload = {
        "text": "This is a sample text that needs to be summarized. It contains important information about various topics. The summarization service will break it into chunks and create a concise summary."
    }
    response = requests.post(f"{BASE_URL}/summarize", json=payload)
    print(f"  Status: {response.status_code}")
    print(f"  Response: {json.dumps(response.json(), indent=2)}")
except Exception as e:
    print(f"  Error: {e}")

# Test 3: Extract text endpoint (would need a file)
print("\n✓ Test 3: Extract text endpoint")
print("  (Requires file upload - skipping automated test)")

# Test 4: Review endpoint
print("\n✓ Test 4: Review endpoint")
try:
    payload = {
        "text": "This is an essay that demonstrates clear writing and originality. The structure is well-organized with proper references. It shows good understanding of the topic."
    }
    response = requests.post(f"{BASE_URL}/review", json=payload)
    print(f"  Status: {response.status_code}")
    print(f"  Response: {json.dumps(response.json(), indent=2)}")
except Exception as e:
    print(f"  Error: {e}")

print("\n" + "=" * 60)
print("API Tests Complete!")
print("=" * 60)
