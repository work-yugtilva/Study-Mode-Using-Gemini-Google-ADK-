#!/usr/bin/env python3
"""
Memory System for Personal AI Tutor
Stores and retrieves user data, learning progress, and session information
"""

import json
import os
import time
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, asdict
import uuid

@dataclass
class UserProfile:
    """User profile data structure"""
    user_id: str
    name: str
    email: str = ""
    grade_level: str = "secondary"
    subjects: List[str] = None
    learning_goals: List[str] = None
    preferred_learning_style: str = "mixed"
    created_at: str = ""
    last_active: str = ""
    
    def __post_init__(self):
        if self.subjects is None:
            self.subjects = []
        if self.learning_goals is None:
            self.learning_goals = []
        if not self.created_at:
            self.created_at = datetime.now().isoformat()
        if not self.last_active:
            self.last_active = datetime.now().isoformat()

@dataclass
class LearningSession:
    """Learning session data structure"""
    session_id: str
    user_id: str
    topic: str
    subtopics: List[str] = None
    start_time: str = ""
    end_time: str = ""
    duration_minutes: int = 0
    questions_asked: int = 0
    concepts_learned: List[str] = None
    difficulty_level: str = "medium"
    satisfaction_rating: int = 0  # 1-5 scale
    
    def __post_init__(self):
        if self.subtopics is None:
            self.subtopics = []
        if self.concepts_learned is None:
            self.concepts_learned = []
        if not self.start_time:
            self.start_time = datetime.now().isoformat()

@dataclass
class ProgressRecord:
    """Learning progress record"""
    record_id: str
    user_id: str
    topic: str
    mastery_level: float  # 0.0 to 1.0
    last_practiced: str
    practice_count: int = 0
    correct_answers: int = 0
    total_questions: int = 0
    weak_areas: List[str] = None
    strengths: List[str] = None
    
    def __post_init__(self):
        if self.weak_areas is None:
            self.weak_areas = []
        if self.strengths is None:
            self.strengths = []

class MemorySystem:
    """Memory system for storing and retrieving user data"""
    
    def __init__(self, data_dir: str = "user_data"):
        self.data_dir = data_dir
        self.ensure_data_directory()
        
    def ensure_data_directory(self):
        """Ensure the data directory exists"""
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)
    
    def _get_file_path(self, data_type: str, identifier: str) -> str:
        """Get file path for storing data"""
        return os.path.join(self.data_dir, f"{data_type}_{identifier}.json")
    
    def _load_data(self, file_path: str) -> Dict:
        """Load data from JSON file"""
        try:
            if os.path.exists(file_path):
                with open(file_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
            return {}
        except Exception as e:
            print(f"Error loading data from {file_path}: {e}")
            return {}
    
    def _save_data(self, file_path: str, data: Dict):
        """Save data to JSON file"""
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Error saving data to {file_path}: {e}")
    
    # User Profile Management
    def create_user_profile(self, name: str, email: str = "", grade_level: str = "secondary") -> str:
        """Create a new user profile and return user_id"""
        user_id = str(uuid.uuid4())
        profile = UserProfile(
            user_id=user_id,
            name=name,
            email=email,
            grade_level=grade_level
        )
        
        file_path = self._get_file_path("profile", user_id)
        self._save_data(file_path, asdict(profile))
        
        # Also save to user index
        self._update_user_index(user_id, name)
        
        return user_id
    
    def get_user_profile(self, user_id: str) -> Optional[UserProfile]:
        """Get user profile by user_id"""
        file_path = self._get_file_path("profile", user_id)
        data = self._load_data(file_path)
        
        if data:
            return UserProfile(**data)
        return None
    
    def update_user_profile(self, user_id: str, **kwargs) -> bool:
        """Update user profile with new data"""
        profile = self.get_user_profile(user_id)
        if not profile:
            return False
        
        # Update fields
        for key, value in kwargs.items():
            if hasattr(profile, key):
                setattr(profile, key, value)
        
        profile.last_active = datetime.now().isoformat()
        
        file_path = self._get_file_path("profile", user_id)
        self._save_data(file_path, asdict(profile))
        return True
    
    def _update_user_index(self, user_id: str, name: str):
        """Update the user index file"""
        index_path = os.path.join(self.data_dir, "user_index.json")
        index = self._load_data(index_path)
        index[user_id] = {
            "name": name,
            "created_at": datetime.now().isoformat()
        }
        self._save_data(index_path, index)
    
    def list_users(self) -> List[Dict[str, str]]:
        """List all users"""
        index_path = os.path.join(self.data_dir, "user_index.json")
        index = self._load_data(index_path)
        return [{"user_id": uid, **data} for uid, data in index.items()]
    
    # Learning Session Management
    def start_learning_session(self, user_id: str, topic: str, subtopics: str = "") -> str:
        """Start a new learning session"""
        session_id = str(uuid.uuid4())
        subtopic_list = [s.strip() for s in subtopics.split(',') if s.strip()] if subtopics else []
        
        session = LearningSession(
            session_id=session_id,
            user_id=user_id,
            topic=topic,
            subtopics=subtopic_list
        )
        
        file_path = self._get_file_path("session", session_id)
        self._save_data(file_path, asdict(session))
        
        # Update user's active sessions
        self._update_user_sessions(user_id, session_id, "start")
        
        return session_id
    
    def end_learning_session(self, session_id: str, satisfaction_rating: int = 0) -> bool:
        """End a learning session"""
        file_path = self._get_file_path("session", session_id)
        data = self._load_data(file_path)
        
        if not data:
            return False
        
        session = LearningSession(**data)
        session.end_time = datetime.now().isoformat()
        session.satisfaction_rating = satisfaction_rating
        
        # Calculate duration
        start_time = datetime.fromisoformat(session.start_time)
        end_time = datetime.fromisoformat(session.end_time)
        session.duration_minutes = int((end_time - start_time).total_seconds() / 60)
        
        self._save_data(file_path, asdict(session))
        
        # Update user's active sessions
        self._update_user_sessions(session.user_id, session_id, "end")
        
        return True
    
    def update_session_progress(self, session_id: str, questions_asked: int = 0, concepts_learned: str = "") -> bool:
        """Update session progress"""
        file_path = self._get_file_path("session", session_id)
        data = self._load_data(file_path)
        
        if not data:
            return False
        
        session = LearningSession(**data)
        session.questions_asked += questions_asked
        
        if concepts_learned:
            new_concepts = [c.strip() for c in concepts_learned.split(',') if c.strip()]
            session.concepts_learned.extend(new_concepts)
        
        self._save_data(file_path, asdict(session))
        return True
    
    def get_user_sessions(self, user_id: str, limit: int = 10) -> List[LearningSession]:
        """Get user's learning sessions"""
        sessions_file = os.path.join(self.data_dir, f"user_sessions_{user_id}.json")
        sessions_data = self._load_data(sessions_file)
        
        sessions = []
        for session_id in sessions_data.get("sessions", []):
            file_path = self._get_file_path("session", session_id)
            data = self._load_data(file_path)
            if data:
                sessions.append(LearningSession(**data))
        
        # Sort by start time (most recent first)
        sessions.sort(key=lambda x: x.start_time, reverse=True)
        return sessions[:limit]
    
    def _update_user_sessions(self, user_id: str, session_id: str, action: str):
        """Update user's session tracking"""
        sessions_file = os.path.join(self.data_dir, f"user_sessions_{user_id}.json")
        sessions_data = self._load_data(sessions_file)
        
        if "sessions" not in sessions_data:
            sessions_data["sessions"] = []
        
        if action == "start":
            sessions_data["sessions"].append(session_id)
        elif action == "end":
            # Keep session in history but mark as ended
            pass
        
        self._save_data(sessions_file, sessions_data)
    
    # Progress Tracking
    def record_progress(self, user_id: str, topic: str, mastery_level: float, 
                       correct_answers: int = 0, total_questions: int = 0, 
                       weak_areas: str = "", strengths: str = "") -> str:
        """Record learning progress for a topic"""
        record_id = str(uuid.uuid4())
        
        weak_areas_list = [w.strip() for w in weak_areas.split(',') if w.strip()] if weak_areas else []
        strengths_list = [s.strip() for s in strengths.split(',') if s.strip()] if strengths else []
        
        progress = ProgressRecord(
            record_id=record_id,
            user_id=user_id,
            topic=topic,
            mastery_level=mastery_level,
            last_practiced=datetime.now().isoformat(),
            correct_answers=correct_answers,
            total_questions=total_questions,
            weak_areas=weak_areas_list,
            strengths=strengths_list
        )
        
        file_path = self._get_file_path("progress", record_id)
        self._save_data(file_path, asdict(progress))
        
        # Update user's progress summary
        self._update_progress_summary(user_id, topic, mastery_level)
        
        return record_id
    
    def get_user_progress(self, user_id: str, topic: str = "") -> List[ProgressRecord]:
        """Get user's progress records"""
        progress_file = os.path.join(self.data_dir, f"user_progress_{user_id}.json")
        progress_data = self._load_data(progress_file)
        
        records = []
        for record_id in progress_data.get("records", []):
            file_path = self._get_file_path("progress", record_id)
            data = self._load_data(file_path)
            if data:
                record = ProgressRecord(**data)
                if not topic or record.topic == topic:
                    records.append(record)
        
        # Sort by last practiced (most recent first)
        records.sort(key=lambda x: x.last_practiced, reverse=True)
        return records
    
    def get_progress_summary(self, user_id: str) -> Dict[str, Any]:
        """Get user's overall progress summary"""
        progress_file = os.path.join(self.data_dir, f"user_progress_{user_id}.json")
        progress_data = self._load_data(progress_file)
        
        return progress_data.get("summary", {
            "total_topics": 0,
            "average_mastery": 0.0,
            "strongest_topics": [],
            "weakest_topics": [],
            "total_practice_time": 0
        })
    
    def _update_progress_summary(self, user_id: str, topic: str, mastery_level: float):
        """Update user's progress summary"""
        progress_file = os.path.join(self.data_dir, f"user_progress_{user_id}.json")
        progress_data = self._load_data(progress_file)
        
        if "summary" not in progress_data:
            progress_data["summary"] = {
                "total_topics": 0,
                "average_mastery": 0.0,
                "strongest_topics": [],
                "weakest_topics": [],
                "total_practice_time": 0
            }
        
        summary = progress_data["summary"]
        
        # Update topic mastery
        if "topic_mastery" not in summary:
            summary["topic_mastery"] = {}
        
        summary["topic_mastery"][topic] = mastery_level
        
        # Recalculate averages
        mastery_values = list(summary["topic_mastery"].values())
        summary["average_mastery"] = sum(mastery_values) / len(mastery_values) if mastery_values else 0.0
        summary["total_topics"] = len(mastery_values)
        
        # Update strongest/weakest topics
        sorted_topics = sorted(summary["topic_mastery"].items(), key=lambda x: x[1], reverse=True)
        summary["strongest_topics"] = [topic for topic, mastery in sorted_topics[:3]]
        summary["weakest_topics"] = [topic for topic, mastery in sorted_topics[-3:]]
        
        self._save_data(progress_file, progress_data)
    
    # Memory Functions for Agent Integration
    def store_user_preference(self, user_id: str, preference_type: str, value: str) -> bool:
        """Store user preference"""
        profile = self.get_user_profile(user_id)
        if not profile:
            return False
        
        if preference_type == "learning_style":
            profile.preferred_learning_style = value
        elif preference_type == "subjects":
            if value not in profile.subjects:
                profile.subjects.append(value)
        elif preference_type == "goals":
            if value not in profile.learning_goals:
                profile.learning_goals.append(value)
        
        return self.update_user_profile(user_id, **asdict(profile))
    
    def get_user_preferences(self, user_id: str) -> Dict[str, Any]:
        """Get user preferences"""
        profile = self.get_user_profile(user_id)
        if not profile:
            return {}
        
        return {
            "learning_style": profile.preferred_learning_style,
            "subjects": profile.subjects,
            "goals": profile.learning_goals,
            "grade_level": profile.grade_level
        }
    
    def remember_conversation_context(self, user_id: str, context: str) -> bool:
        """Store conversation context for the user"""
        context_file = os.path.join(self.data_dir, f"context_{user_id}.json")
        context_data = self._load_data(context_file)
        
        if "contexts" not in context_data:
            context_data["contexts"] = []
        
        context_data["contexts"].append({
            "context": context,
            "timestamp": datetime.now().isoformat()
        })
        
        # Keep only last 10 contexts
        context_data["contexts"] = context_data["contexts"][-10:]
        
        self._save_data(context_file, context_data)
        return True
    
    def get_conversation_context(self, user_id: str) -> List[str]:
        """Get recent conversation contexts"""
        context_file = os.path.join(self.data_dir, f"context_{user_id}.json")
        context_data = self._load_data(context_file)
        
        contexts = context_data.get("contexts", [])
        return [ctx["context"] for ctx in contexts[-5:]]  # Last 5 contexts

# Global memory system instance
memory_system = MemorySystem()

# Memory functions for agent integration
def create_user_profile(name: str, email: str = "", grade_level: str = "secondary") -> str:
    """Create a new user profile"""
    return memory_system.create_user_profile(name, email, grade_level)

def get_user_profile(user_id: str) -> dict:
    """Get user profile data"""
    profile = memory_system.get_user_profile(user_id)
    return asdict(profile) if profile else {}

def update_user_profile(user_id: str, **kwargs) -> bool:
    """Update user profile"""
    return memory_system.update_user_profile(user_id, **kwargs)

def start_learning_session(user_id: str, topic: str, subtopics: str = "") -> str:
    """Start a new learning session"""
    return memory_system.start_learning_session(user_id, topic, subtopics)

def end_learning_session(session_id: str, satisfaction_rating: int = 0) -> bool:
    """End a learning session"""
    return memory_system.end_learning_session(session_id, satisfaction_rating)

def record_progress(user_id: str, topic: str, mastery_level: float, 
                   correct_answers: int = 0, total_questions: int = 0, 
                   weak_areas: str = "", strengths: str = "") -> str:
    """Record learning progress"""
    return memory_system.record_progress(user_id, topic, mastery_level, 
                                       correct_answers, total_questions, 
                                       weak_areas, strengths)

def get_user_progress(user_id: str, topic: str = "") -> list:
    """Get user's progress records"""
    records = memory_system.get_user_progress(user_id, topic)
    return [asdict(record) for record in records]

def store_user_preference(user_id: str, preference_type: str, value: str) -> bool:
    """Store user preference"""
    return memory_system.store_user_preference(user_id, preference_type, value)

def get_user_preferences(user_id: str) -> dict:
    """Get user preferences"""
    return memory_system.get_user_preferences(user_id)

def remember_conversation_context(user_id: str, context: str) -> bool:
    """Remember conversation context"""
    return memory_system.remember_conversation_context(user_id, context)

def get_conversation_context(user_id: str) -> list:
    """Get conversation context"""
    return memory_system.get_conversation_context(user_id)

if __name__ == "__main__":
    # Test the memory system
    print("🧠 Testing Memory System")
    print("=" * 30)
    
    # Create a test user
    user_id = create_user_profile("Test Student", "test@example.com", "high school")
    print(f"✅ Created user: {user_id}")
    
    # Start a learning session
    session_id = start_learning_session(user_id, "Algebra", "equations, functions")
    print(f"✅ Started session: {session_id}")
    
    # Record progress
    progress_id = record_progress(user_id, "Algebra", 0.7, 8, 10, "quadratic equations", "linear equations")
    print(f"✅ Recorded progress: {progress_id}")
    
    # Get user data
    profile = get_user_profile(user_id)
    print(f"✅ User profile: {profile['name']}")
    
    progress = get_user_progress(user_id)
    print(f"✅ Progress records: {len(progress)}")
    
    print("\n🎉 Memory system is working!")
