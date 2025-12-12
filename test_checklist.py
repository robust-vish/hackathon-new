"""
Test script to verify checklist updating works correctly
"""

from checklist_manager import ChecklistManager
from llm_handler import LLMHandler

# Create instances
checklist = ChecklistManager()
llm = LLMHandler(checklist)

print("="*60)
print("Testing Checklist Update Mechanism")
print("="*60)

# Test 1: Buylead discussion
print("\n Test 1: Simulating buylead discussion")
response = llm.process_message("The buybleads I'm getting are quite good quality.")
print(f"AI Response: {response[:100]}...")
print(f"Completion: {checklist.get_completion_percentage()}%")
print(f"Buylead status: {checklist.checklist['buylead_feedback']['sub_points']}")

# Test 2: Catalogue discussion
print("\n✅ Test 2: Simulating catalogue discussion")
response = llm.process_message("My product catalogue has 50 items listed.")
print(f"AI Response: {response[:100]}...")
print(f"Completion: {checklist.get_completion_percentage()}%")
print(f"Catalogue status: {checklist.checklist['catalogue_discussion']['sub_points']}")

# Test 3: PNS discussion
print("\n✅ Test 3: Simulating PNS discussion")
response = llm.process_message("The preferred number service is working fine.")
print(f"AI Response: {response[:100]}...")
print(f"Completion: {checklist.get_completion_percentage()}%")
print(f"PNS status: {checklist.checklist['pns_service']['sub_points']}")

# Test 4: LMS discussion
print("\n✅ Test 4: Simulating LMS discussion")
response = llm.process_message("I use the lead management system regularly.")
print(f"AI Response: {response[:100]}...")
print(f"Completion: {checklist.get_completion_percentage()}%")
print(f"LMS status: {checklist.checklist['lms_feedback']['sub_points']}")

# Test 5: Ratings discussion
print("\n✅ Test 5: Simulating ratings discussion")
response = llm.process_message("My rating is 4.5 stars currently.")
print(f"AI Response: {response[:100]}...")
print(f"Completion: {checklist.get_completion_percentage()}%")
print(f"Ratings status: {checklist.checklist['ratings_review']['sub_points']}")

# Final summary
print("\n" + "="*60)
print("FINAL SUMMARY")
print("="*60)
summary = checklist.get_summary()
print(f"Overall Completion: {summary['completion_percentage']}%")
print(f"Topics Covered: {summary['completed_topics']}")
print(f"Topics Pending: {summary['pending_topics']}")
print("="*60)
