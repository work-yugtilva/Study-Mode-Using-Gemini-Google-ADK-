#!/usr/bin/env python3
"""
Demo script showing the memory system integration with the Personal AI Tutor
"""

from my_agent.agent import root_agent
from memory_system import (
    create_user_profile, get_user_profile, update_user_profile,
    start_learning_session, end_learning_session, record_progress,
    get_user_progress, store_user_preference, get_user_preferences,
    remember_conversation_context, get_conversation_context
)

def demo_memory_system():
    """Demonstrate the memory system capabilities"""
    
    print("🧠 Personal AI Tutor - Memory System Demo")
    print("=" * 50)
    
    # 1. Create a user profile
    print("\n1️⃣ Creating User Profile")
    print("-" * 30)
    user_id = create_user_profile("Alice Johnson", "alice@example.com", "high school")
    print(f"✅ Created user profile: {user_id}")
    
    # 2. Update user profile with preferences
    print("\n2️⃣ Setting User Preferences")
    print("-" * 30)
    update_user_profile(user_id, subjects=["Mathematics", "Physics"], 
                       learning_goals=["Master calculus", "Understand quantum mechanics"],
                       preferred_learning_style="visual")
    print("✅ Updated user preferences")
    
    # 3. Start a learning session
    print("\n3️⃣ Starting Learning Session")
    print("-" * 30)
    session_id = start_learning_session(user_id, "Calculus", "derivatives, integrals")
    print(f"✅ Started learning session: {session_id}")
    
    # 4. Record some progress
    print("\n4️⃣ Recording Learning Progress")
    print("-" * 30)
    progress_id = record_progress(user_id, "Calculus", 0.6, 7, 10, 
                                "chain rule", "basic derivatives")
    print(f"✅ Recorded progress: {progress_id}")
    
    # 5. Store conversation context
    print("\n5️⃣ Storing Conversation Context")
    print("-" * 30)
    remember_conversation_context(user_id, "Student is struggling with chain rule in calculus")
    remember_conversation_context(user_id, "Need to focus on visual examples for derivatives")
    print("✅ Stored conversation context")
    
    # 6. Retrieve user data
    print("\n6️⃣ Retrieving User Data")
    print("-" * 30)
    profile = get_user_profile(user_id)
    print(f"User: {profile['name']}")
    print(f"Email: {profile['email']}")
    print(f"Grade: {profile['grade_level']}")
    print(f"Subjects: {profile['subjects']}")
    print(f"Learning Goals: {profile['learning_goals']}")
    
    # 7. Get progress summary
    print("\n7️⃣ Progress Summary")
    print("-" * 30)
    progress_records = get_user_progress(user_id)
    print(f"Total progress records: {len(progress_records)}")
    for record in progress_records:
        print(f"  - {record['topic']}: {record['mastery_level']:.1%} mastery")
    
    # 8. Get conversation context
    print("\n8️⃣ Conversation Context")
    print("-" * 30)
    context = get_conversation_context(user_id)
    print("Recent conversation topics:")
    for i, ctx in enumerate(context, 1):
        print(f"  {i}. {ctx}")
    
    # 9. End the learning session
    print("\n9️⃣ Ending Learning Session")
    print("-" * 30)
    end_learning_session(session_id, satisfaction_rating=4)
    print("✅ Ended learning session")
    
    print("\n🎉 Memory System Demo Complete!")
    print("\n📋 What the Agent Can Now Do:")
    print("✅ Store and retrieve user profiles")
    print("✅ Track learning sessions")
    print("✅ Record learning progress")
    print("✅ Remember conversation context")
    print("✅ Store user preferences")
    print("✅ Provide personalized learning experiences")

def demo_agent_with_memory():
    """Show how the agent can use memory functions"""
    
    print("\n🤖 Agent Memory Integration Demo")
    print("=" * 40)
    
    # Show agent capabilities
    print(f"Agent Name: {root_agent.name}")
    print(f"Model: {root_agent.model}")
    print(f"Total Tools: {len(root_agent.tools)}")
    
    print("\n🔧 Available Memory Tools:")
    memory_tools = [
        "create_user_profile", "get_user_profile", "update_user_profile",
        "start_learning_session", "end_learning_session", "record_progress",
        "get_user_progress", "store_user_preference", "get_user_preferences",
        "remember_conversation_context", "get_conversation_context"
    ]
    
    for i, tool in enumerate(memory_tools, 1):
        print(f"  {i:2d}. {tool}")
    
    print("\n📚 Available Educational Tools:")
    edu_tools = [
        "content_fetcher", "quiz_generator", "progress_tracker",
        "hint_explainer", "resource_search"
    ]
    
    for i, tool in enumerate(edu_tools, 1):
        print(f"  {i:2d}. {tool}")
    
    print("\n🌐 Other Tools:")
    print("  1. google_search")
    
    print(f"\n✅ Total: {len(memory_tools) + len(edu_tools) + 1} tools available!")

if __name__ == "__main__":
    # Run the memory system demo
    demo_memory_system()
    
    # Show agent integration
    demo_agent_with_memory()
    
    print("\n🚀 Your Personal AI Tutor now has:")
    print("   • Persistent memory across sessions")
    print("   • User profile management")
    print("   • Learning progress tracking")
    print("   • Conversation context memory")
    print("   • Personalized learning experiences")
    print("   • Comprehensive educational tools")
    print("\n🎓 Ready to provide intelligent, personalized tutoring!")
