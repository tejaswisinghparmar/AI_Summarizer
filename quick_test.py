#!/usr/bin/env python3
"""
Quick test of API endpoints to verify they're working
"""
import requests
import json

BASE_URL = "http://127.0.0.1:8000"

print("\n" + "="*70)
print("Testing API Endpoints")
print("="*70 + "\n")

# Test 1: Root endpoint
print("1️⃣  Testing Root Endpoint...")
try:
    response = requests.get(f"{BASE_URL}/")
    print(f"   Status: {response.status_code}")
    print(f"   Response: {response.json()}")
    print("   ✅ PASS\n")
except Exception as e:
    print(f"   ❌ FAIL: {e}\n")

# Test 2: Summarize endpoint
print("2️⃣  Testing Summarization Endpoint...")
try:
    payload = {"text": "Python is a programming language. It is widely used. It is easy to learn."}
    response = requests.post(f"{BASE_URL}/summarize", json=payload, timeout=120)
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        result = response.json()
        print(f"   Original Length: {result.get('original_text_length')}")
        print(f"   Summary: {result.get('summary')[:100]}...")
        print("   ✅ PASS\n")
    else:
        print(f"   ❌ Error: {response.text}\n")
except Exception as e:
    print(f"   ❌ FAIL: {e}\n")

# Test 3: Review endpoint
print("3️⃣  Testing Review Endpoint...")
try:
    payload = {"text": "This is a well-written essay with clear structure and proper references. It demonstrates original thinking and good organization."}
    response = requests.post(f"{BASE_URL}/review", json=payload, timeout=120)
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        result = response.json()
        print(f"   Clarity Score: {result.get('clarity', {}).get('score')}/10")
        print(f"   Structure Score: {result.get('structure', {}).get('score')}/10")
        print("   ✅ PASS\n")
    else:
        print(f"   ❌ Error: {response.text}\n")
except Exception as e:
    print(f"   ❌ FAIL: {e}\n")

print("="*70)
print("API Tests Complete! ✅")
print("="*70 + "\n")
