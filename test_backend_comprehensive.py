#!/usr/bin/env python3
"""
Comprehensive API Testing Script for AI Academic Copilot
Tests all three endpoints with various scenarios
"""
import requests
import json
import time
from pathlib import Path

BASE_URL = "http://127.0.0.1:8000"

def print_header(text):
    print("\n" + "=" * 70)
    print(f"  {text}")
    print("=" * 70)

def print_test(test_num, name):
    print(f"\n[Test {test_num}] {name}")
    print("-" * 70)

def test_root_endpoint():
    """Test 1: Root endpoint"""
    print_test(1, "Root Endpoint - Welcome Message")
    try:
        response = requests.get(f"{BASE_URL}/")
        if response.status_code == 200:
            print(f"✅ Status: {response.status_code}")
            print(f"Response: {json.dumps(response.json(), indent=2)}")
            return True
        else:
            print(f"❌ Status: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def test_summarize_short_text():
    """Test 2: Summarize short text"""
    print_test(2, "Summarize - Short Text")
    try:
        payload = {
            "text": "Python is a high-level programming language known for its simplicity and readability. It supports multiple programming paradigms including procedural, object-oriented, and functional programming. Python is widely used in web development, data science, artificial intelligence, scientific computing, and automation. Its extensive standard library and large ecosystem of third-party packages make it a versatile choice for developers."
        }
        response = requests.post(f"{BASE_URL}/summarize", json=payload, timeout=60)
        if response.status_code == 200:
            print(f"✅ Status: {response.status_code}")
            result = response.json()
            print(f"Original length: {result.get('original_text_length')} characters")
            print(f"Summary: {result.get('summary')}")
            return True
        else:
            print(f"❌ Status: {response.status_code}")
            print(f"Response: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def test_summarize_long_text():
    """Test 3: Summarize longer text"""
    print_test(3, "Summarize - Longer Academic Text")
    try:
        long_text = """
        Machine learning is a subset of artificial intelligence that focuses on the development of algorithms 
        and statistical models that enable computers to improve their performance on tasks through experience. 
        Rather than being explicitly programmed to perform a task, machine learning systems learn from data.
        
        There are three main types of machine learning: supervised learning, unsupervised learning, and reinforcement learning.
        
        Supervised learning involves training a model on labeled data where both input and output are known. 
        Common applications include classification and regression tasks. For example, predicting house prices based on features 
        like size, location, and age is a supervised learning problem.
        
        Unsupervised learning works with unlabeled data to discover hidden patterns or structures. 
        Clustering and dimensionality reduction are common unsupervised learning techniques.
        
        Reinforcement learning involves an agent learning to make decisions by interacting with an environment, 
        receiving rewards or penalties for its actions.
        
        Deep learning, a subset of machine learning, uses artificial neural networks with multiple layers to process information.
        It has revolutionized fields like computer vision and natural language processing.
        
        Machine learning applications are everywhere: recommendation systems in Netflix and Amazon, 
        autonomous vehicles, medical diagnosis systems, and natural language processing for chatbots.
        """
        payload = {"text": long_text}
        response = requests.post(f"{BASE_URL}/summarize", json=payload, timeout=60)
        if response.status_code == 200:
            print(f"✅ Status: {response.status_code}")
            result = response.json()
            print(f"Original length: {result.get('original_text_length')} characters")
            print(f"Summary: {result.get('summary')}")
            return True
        else:
            print(f"❌ Status: {response.status_code}")
            print(f"Response: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def test_review_good_essay():
    """Test 4: Review a well-written essay"""
    print_test(4, "Review - Well-Written Essay")
    try:
        payload = {
            "text": """
            The Impact of Artificial Intelligence on Modern Education
            
            Artificial Intelligence (AI) is revolutionizing the educational landscape in unprecedented ways. 
            This essay examines the transformative effects of AI on teaching and learning methodologies.
            
            First, AI enables personalized learning experiences. Adaptive learning systems analyze individual 
            student performance and tailor content to their specific needs, paces, and learning styles. 
            This personalization improves student engagement and outcomes significantly.
            
            Second, AI automates administrative tasks, allowing educators to focus on instruction. 
            From grading papers to managing student records, AI systems handle routine work efficiently, 
            freeing up valuable time for meaningful teacher-student interactions.
            
            Third, AI provides intelligent tutoring systems that offer real-time feedback and support. 
            These systems can identify knowledge gaps and suggest targeted interventions.
            
            In conclusion, while AI presents challenges regarding data privacy and job displacement, 
            its benefits for personalized education, administrative efficiency, and intelligent support 
            make it an invaluable tool for modern education. As technology continues to evolve, 
            educational institutions must embrace AI responsibly to enhance learning outcomes.
            
            References:
            1. Smith, J. (2023). AI in Education: A Comprehensive Review.
            2. Johnson, K. (2023). Personalized Learning Through Technology.
            3. Williams, R. (2023). The Future of Adaptive Learning Systems.
            """
        }
        response = requests.post(f"{BASE_URL}/review", json=payload, timeout=120)
        if response.status_code == 200:
            print(f"✅ Status: {response.status_code}")
            result = response.json()
            print(f"Review Results:")
            for criterion, data in result.items():
                print(f"  {criterion.capitalize()}:")
                print(f"    Score: {data.get('score')}/10")
                print(f"    Feedback: {data.get('feedback')}")
            return True
        else:
            print(f"❌ Status: {response.status_code}")
            print(f"Response: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def test_review_poor_essay():
    """Test 5: Review a poorly-written essay"""
    print_test(5, "Review - Needs Improvement Essay")
    try:
        payload = {
            "text": """
            climate change is bad. the earth is getting hot. people are doing bad things to the planet. 
            we need to stop burning fossils. cars are bad. factories make pollution. 
            the weather is getting weird. we should plant more trees. 
            also we should use solar panels. thats about it.
            """
        }
        response = requests.post(f"{BASE_URL}/review", json=payload, timeout=120)
        if response.status_code == 200:
            print(f"✅ Status: {response.status_code}")
            result = response.json()
            print(f"Review Results:")
            for criterion, data in result.items():
                print(f"  {criterion.capitalize()}:")
                print(f"    Score: {data.get('score')}/10")
                print(f"    Feedback: {data.get('feedback')}")
            return True
        else:
            print(f"❌ Status: {response.status_code}")
            print(f"Response: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def test_extract_text_json_payload():
    """Test 6: Extract text endpoint exists"""
    print_test(6, "Extract Text - Verify Endpoint")
    try:
        # Check if endpoint exists by testing with empty data
        response = requests.post(f"{BASE_URL}/extract_text", files={}, timeout=30)
        # Should get 400 error since no file provided
        if response.status_code in [400, 422]:
            print(f"✅ Endpoint exists and validates input correctly")
            print(f"   Status: {response.status_code} (expected - no file provided)")
            return True
        else:
            print(f"⚠️ Unexpected status: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def run_all_tests():
    """Run all tests"""
    print_header("AI ACADEMIC COPILOT - COMPREHENSIVE API TEST SUITE")
    
    results = []
    
    # Test 1: Root endpoint
    results.append(("Root Endpoint", test_root_endpoint()))
    time.sleep(1)
    
    # Test 2: Summarize short text
    results.append(("Summarize Short Text", test_summarize_short_text()))
    time.sleep(2)
    
    # Test 3: Summarize long text
    results.append(("Summarize Long Text", test_summarize_long_text()))
    time.sleep(2)
    
    # Test 4: Review good essay
    results.append(("Review Good Essay", test_review_good_essay()))
    time.sleep(2)
    
    # Test 5: Review poor essay
    results.append(("Review Poor Essay", test_review_poor_essay()))
    time.sleep(2)
    
    # Test 6: Extract text endpoint
    results.append(("Extract Text Endpoint", test_extract_text_json_payload()))
    
    # Print summary
    print_header("TEST SUMMARY")
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {test_name}")
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 ALL TESTS PASSED! Backend is fully functional.")
    else:
        print(f"\n⚠️ {total - passed} test(s) failed. Check the output above.")
    
    print("=" * 70 + "\n")

if __name__ == "__main__":
    print("\n⏳ Starting API tests... Make sure the server is running on http://127.0.0.1:8000\n")
    run_all_tests()
