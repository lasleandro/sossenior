#!/usr/bin/env python3
"""
Test script for auto-save functionality
"""

import asyncio
import httpx
import json
import uuid
from datetime import datetime

BASE_URL = "http://localhost:8000"

async def test_autosave_functionality():
    """Test the auto-save endpoints"""
    
    print("🧪 Testing Auto-Save Functionality")
    print("=" * 50)
    
    # Generate a unique session ID for testing
    session_id = f"test_session_{uuid.uuid4().hex[:8]}"
    print(f"Using session ID: {session_id}")
    
    async with httpx.AsyncClient() as client:
        try:
            # Test 1: Save partial form data (Step 1)
            print("\n1. Testing partial save (Step 1)...")
            partial_data_step1 = {
                "respondent_type": "familiar",
                "age_range": "30-45",
                "income_range": "6001-10000",
                "session_id": session_id,
                "current_step": 1
            }
            
            response = await client.post(
                f"{BASE_URL}/api/contact/partial",
                json=partial_data_step1
            )
            
            if response.status_code == 200:
                result = response.json()
                print(f"✅ Step 1 saved: {result['message']}")
                submission_id = result['id']
            else:
                print(f"❌ Step 1 failed: {response.status_code} - {response.text}")
                return
            
            # Test 2: Update with more data (Step 2)
            print("\n2. Testing partial update (Step 2)...")
            partial_data_step2 = {
                "difficult_tasks": ["pagamento_contas", "gov_inss"],
                "other_task": "Problemas com internet banking",
                "session_id": session_id,
                "current_step": 2
            }
            
            response = await client.post(
                f"{BASE_URL}/api/contact/partial",
                json=partial_data_step2
            )
            
            if response.status_code == 200:
                result = response.json()
                print(f"✅ Step 2 updated: {result['message']}")
            else:
                print(f"❌ Step 2 failed: {response.status_code} - {response.text}")
                return
            
            # Test 3: Retrieve saved data
            print("\n3. Testing data retrieval...")
            response = await client.get(f"{BASE_URL}/api/contact/partial/{session_id}")
            
            if response.status_code == 200:
                result = response.json()
                if result['found']:
                    print("✅ Data retrieved successfully:")
                    data = result['data']
                    print(f"   - Respondent type: {data.get('respondent_type')}")
                    print(f"   - Age range: {data.get('age_range')}")
                    print(f"   - Income range: {data.get('income_range')}")
                    print(f"   - Difficult tasks: {data.get('difficult_tasks')}")
                    print(f"   - Current step: {data.get('current_step')}")
                    print(f"   - Is complete: {data.get('is_complete')}")
                else:
                    print("❌ No data found for session")
                    return
            else:
                print(f"❌ Retrieval failed: {response.status_code} - {response.text}")
                return
            
            # Test 4: Complete form submission
            print("\n4. Testing complete form submission...")
            complete_data = {
                "respondent_type": "familiar",
                "age_range": "30-45", 
                "income_range": "6001-10000",
                "difficult_tasks": ["pagamento_contas", "gov_inss"],
                "other_task": "Problemas com internet banking",
                "would_use_service": "sim",
                "preferred_access": "presencial",
                "email": f"test_{session_id}@example.com",
                "whatsapp": "(11) 99999-9999",
                "notification_preference": "email",
                "urgency_level": "urgente"
            }
            
            response = await client.post(
                f"{BASE_URL}/api/contact",
                json=complete_data
            )
            
            if response.status_code == 200:
                result = response.json()
                print(f"✅ Complete submission successful: {result['message']}")
            else:
                print(f"❌ Complete submission failed: {response.status_code} - {response.text}")
            
            print("\n🎉 All tests completed!")
            
        except Exception as e:
            print(f"❌ Test failed with error: {e}")

def main():
    print("Make sure the server is running on http://localhost:8000")
    print("You can start it with: python -m uvicorn src.main:app --reload --port 8000")
    print()
    
    try:
        asyncio.run(test_autosave_functionality())
    except KeyboardInterrupt:
        print("\n\n⏹️  Tests interrupted by user")
    except Exception as e:
        print(f"\n❌ Test suite failed: {e}")

if __name__ == "__main__":
    main()
