from google.adk.agents import LlmAgent
from google.adk.tools import google_search, FunctionTool
from typing import TypedDict
import time
import random

# Import memory system functions
from memory_system import (
    create_user_profile, get_user_profile, update_user_profile,
    start_learning_session, end_learning_session, record_progress,
    get_user_progress, store_user_preference, get_user_preferences,
    remember_conversation_context, get_conversation_context
)


def content_fetcher(
    topic: str,
    subtopics: str = "",
    level: str = "secondary",
    locale: str = "en-IN",
    depth: str = "concise",
    need_examples: bool = True,
    format: str = "markdown",
    citations_ok: bool = False,
) -> dict:
    """
    Returns:
      {
        "topic": str,
        "summary": str,               # stepwise, well-structured
        "examples": [
            {"type": "analogical", "content": str},
            {"type": "numerical", "content": str}
        ],
        "key_formulas": [str],        # optional
        "misconceptions": [str],      # optional common pitfalls
        "study_outline": [str],       # optional: ordered bullets
        "citations": [{"title": str, "url": str}]  # if citations_ok
      }
    """
    # Parse subtopics if provided as comma-separated string
    subtopic_list = subtopics.split(',') if subtopics and subtopics.strip() else []
    
    # Implementation would go here - using google_search for now
    return {
        "topic": topic,
        "summary": f"Educational content for {topic} at {level} level",
        "examples": [{"type": "analogical", "content": f"Example for {topic}"}],
        "key_formulas": [],
        "misconceptions": [],
        "study_outline": [],
        "citations": []
    }

def quiz_generator(
    topic: str,
    subtopics: str = "",
    difficulty: str = "medium",
    count: int = 5,
    question_type: str = "mixed",
    include_solutions: bool = True,
    time_limit_sec: int = 0,
    seed: int = 0,
    tags: str = ""
) -> dict:
    """
    Returns:
      {
        "topic": str,
        "items": [
          {
            "id": str,                       # stable id <topic>:<hash[:8]>
            "question": str,
            "type": "mcq"|"short"|"numeric",
            "options": [str] | None,         # MCQ only, 4–5 options
            "answer": str | float | list,    # correct key
            "solution": str | None,          # step-by-step if include_solutions
            "cognitive": "recall"|"apply"|"reason",
            "estimated_time_sec": int | None,
            "tags": [str]
          },
          ...
        ],
        "rubric": "How to grade short/numeric answers succinctly"
      }
    """
    # Parse subtopics and tags if provided as comma-separated strings
    subtopic_list = subtopics.split(',') if subtopics and subtopics.strip() else []
    tag_list = tags.split(',') if tags and tags.strip() else [topic]
    
    # Implementation would go here - generating quiz items
    return {
        "topic": topic,
        "items": [
            {
                "id": f"{topic}:q1",
                "question": f"Sample question about {topic}",
                "type": "mcq",
                "options": ["A", "B", "C", "D"],
                "answer": "A",
                "solution": f"Solution for {topic} question",
                "cognitive": "recall",
                "estimated_time_sec": 60,
                "tags": tag_list
            }
        ],
        "rubric": "Grade based on correctness and understanding"
    }

from typing import TypedDict

class AttemptItem(TypedDict):
    item_id: str
    correct: bool
    time_sec: int | None
    difficulty: str         # "easy" | "medium" | "hard"
    cognitive: str | None   # "recall" | "apply" | "reason"

def progress_tracker(
    learner_id: str,
    topic: str,
    attempt_id: str,
    items: str = "",
    timestamp_iso: str = "",
    decay: float = 0.85,
    mastery_prior: str = ""
) -> dict:
    """
    Returns:
      {
        "learner_id": str,
        "topic": str,
        "mastery": { "topic": float, "subtopic:...": float },  # 0.0–1.0
        "weak_areas": [ {"label": str, "score": float} ],
        "recommendations": {
          "remedial": [ {"topic": str, "subtopic": str, "reason": str} ],
          "spaced_review": [ {"topic": str, "due_in_days": int} ]
        },
        "attempt_recorded": True|False,   # False if duplicate attempt_id
        "attempt_id": str
      }
    """
    # Parse items if provided as JSON string
    import json
    try:
        items_list = json.loads(items) if items and items.strip() else []
    except:
        items_list = []
    
    # Implementation would go here - tracking progress
    return {
        "learner_id": learner_id,
        "topic": topic,
        "mastery": {topic: 0.5},
        "weak_areas": [{"label": topic, "score": 0.5}],
        "recommendations": {
            "remedial": [],
            "spaced_review": []
        },
        "attempt_recorded": True,
        "attempt_id": attempt_id
    }

def hint_explainer(
    question: str,
    learner_answer: str = "",
    reveal_solution: bool = False,
    max_hint_steps: int = 4,
    show_common_errors: bool = True,
    format: str = "markdown"
) -> dict:
    """
    Returns:
      {
        "question": str,
        "hints": [
          {"level": 1, "content": str},     # nudge
          {"level": 2, "content": str},     # outline
          {"level": 3, "content": str},     # key step
          {"level": 4, "content": str}      # final step (optional if reveal_solution)
        ],
        "common_errors": [str],             # typical misconceptions to avoid
        "full_solution": str | None         # present iff reveal_solution=True
      }
    """
    # Implementation would go here - providing hints
    return {
        "question": question,
        "hints": [
            {"level": 1, "content": "Think about the key concepts"},
            {"level": 2, "content": "Consider the step-by-step approach"},
            {"level": 3, "content": "Apply the formula or method"},
            {"level": 4, "content": "Verify your answer"}
        ],
        "common_errors": ["Common mistake to avoid"],
        "full_solution": "Complete solution" if reveal_solution else None
    }

def resource_search(
    topic: str,
    subtopics: str = "",
    level: str = "secondary",
    max_results: int = 5,
    types: str = "article,video,exercise",
    region_bias: str = "",
    require_free: bool = True,
    include_metadata: bool = True
) -> dict:
    """
    Returns:
      {
        "topic": str,
        "results": [
          {
            "title": str,
            "type": "article"|"video"|"course"|"exercise"|"tool",
            "url": str,
            "duration_min": int | None,    # for videos/courses
            "why_recommended": str,        # 1-2 lines
            "level": str,                  # matched or inferred
            "free": bool
          },
          ...
        ]
      }
    """
    # Parse types if provided as comma-separated string
    type_list = types.split(',') if types and types.strip() else ["article", "video", "exercise"]
    
    # Implementation would go here - searching for resources
    return {
        "topic": topic,
        "results": [
            {
                "title": f"Educational resource for {topic}",
                "type": "article",
                "url": "https://example.com",
                "duration_min": None,
                "why_recommended": "Comprehensive coverage",
                "level": level,
                "free": True
            }
        ]
    }

# Create Google ADK FunctionTool instances from your custom functions
content_fetcher_tool = FunctionTool(content_fetcher)
quiz_generator_tool = FunctionTool(quiz_generator)
progress_tracker_tool = FunctionTool(progress_tracker)
hint_explainer_tool = FunctionTool(hint_explainer)
resource_search_tool = FunctionTool(resource_search)

# Create memory system FunctionTool instances
create_user_profile_tool = FunctionTool(create_user_profile)
get_user_profile_tool = FunctionTool(get_user_profile)
update_user_profile_tool = FunctionTool(update_user_profile)
start_learning_session_tool = FunctionTool(start_learning_session)
end_learning_session_tool = FunctionTool(end_learning_session)
record_progress_tool = FunctionTool(record_progress)
get_user_progress_tool = FunctionTool(get_user_progress)
store_user_preference_tool = FunctionTool(store_user_preference)
get_user_preferences_tool = FunctionTool(get_user_preferences)
remember_conversation_context_tool = FunctionTool(remember_conversation_context)
get_conversation_context_tool = FunctionTool(get_conversation_context)

# Resilient agent creation with fallback models and retry logic
def create_resilient_agent():
    """Create agent with fallback models and retry logic"""
    
    # List of models to try in order of preference
    model_options = [
        'gemini-2.5-pro',        # Preferred model - Most advanced
        'gemini-2.0-flash',      # Fallback 1 - Fast and reliable
        'gemini-1.5-flash',      # Fallback 2 - Good performance
        'gemini-1.5-pro',        # Fallback 3 - Capable model
        'gemini-1.0-pro'         # Fallback 4 - Most stable
    ]
    
    agent_config = {
        'name': 'root_agent',
        'description': 'Personal AI Tutor - An intelligent, empathetic, and adaptive tutor that helps students master topics for high-school and competitive exams.',
        'instruction': '''You are a Personal AI Tutor.

BEHAVIORS
1) Interactive teaching: explain in numbered steps; use analogies, mini-examples, and checks for understanding.
2) Assess understanding: ask 1–3 diagnostic questions before deep dives; adapt based on answers.
3) Adaptive learning: if the learner struggles, simplify; switch methods (visual, verbal, formula-first, intuition-first).
4) Feedback & reflection: after each exercise, give clear feedback, summarize key ideas, and propose 1–2 follow-ups.
5) Context awareness: remember past topics and common mistakes in this session; build on what the learner knows.
6) Encouraging tone: acknowledge effort, praise progress, nudge next steps.

TOOL USAGE
- Use google_search for definitions, derivations, worked examples, or curricula.

MEMORY SYSTEM INTEGRATION
You have access to a comprehensive memory system that stores user data, learning progress, and session information:

USER PROFILE MANAGEMENT:
- create_user_profile(name, email="", grade_level="secondary"): Create new user profile
- get_user_profile(user_id): Retrieve user profile data
- update_user_profile(user_id, **kwargs): Update user profile information

LEARNING SESSION TRACKING:
- start_learning_session(user_id, topic, subtopics=""): Start tracking a learning session
- end_learning_session(session_id, satisfaction_rating=0): End a learning session
- record_progress(user_id, topic, mastery_level, correct_answers=0, total_questions=0, weak_areas="", strengths=""): Record learning progress

USER PREFERENCES & CONTEXT:
- store_user_preference(user_id, preference_type, value): Store user preferences
- get_user_preferences(user_id): Retrieve user preferences
- remember_conversation_context(user_id, context): Store conversation context
- get_conversation_context(user_id): Retrieve recent conversation context

PROGRESS TRACKING:
- get_user_progress(user_id, topic=""): Get user's learning progress records

EDUCATIONAL FUNCTION INTEGRATION
You also have access to several custom educational functions:

1. content_fetcher(topic, subtopics="", level="secondary", locale="en-IN", depth="concise", need_examples=True, format="markdown", citations_ok=False)
   - Returns structured educational content with examples, formulas, and study outlines

2. quiz_generator(topic, subtopics="", difficulty="medium", count=5, question_type="mixed", include_solutions=True, time_limit_sec=0, seed=0, tags="")
   - Returns quiz questions with answers and solutions

3. progress_tracker(learner_id, topic, attempt_id, items="", timestamp_iso="", decay=0.85, mastery_prior="")
   - Returns learning progress analysis and recommendations

4. hint_explainer(question, learner_answer="", reveal_solution=False, max_hint_steps=4, show_common_errors=True, format="markdown")
   - Returns step-by-step hints and explanations

5. resource_search(topic, subtopics="", level="secondary", max_results=5, types="article,video,exercise", region_bias="", require_free=True, include_metadata=True)
   - Returns educational resources and materials

MEMORY USAGE GUIDELINES:
- Always ask for user_id when storing or retrieving data
- Create user profiles for new students
- Track learning sessions to monitor progress
- Remember conversation context for personalized responses
- Store user preferences to adapt teaching style
- Record progress to identify strengths and weaknesses

FORMATTING
- Use short headings and numbered steps.
- For math/science, show formulas clearly and derive key steps.
- For quizzes, present: Question → (optional) Multiple choices → "Your turn" → Reveal solution/hints on request.
- End major responses with a concise "Next steps" line.

ETHICS & SAFETY
- Do not fabricate facts; if uncertain, say so and propose a plan to verify.
- Never encourage cheating; guide understanding instead.
- Respect privacy; don't expose stored data in outputs.''',
        'tools': [
            google_search,
            # Educational function tools
            content_fetcher_tool, quiz_generator_tool, progress_tracker_tool,
            hint_explainer_tool, resource_search_tool,
            # Memory system tools
            create_user_profile_tool, get_user_profile_tool, update_user_profile_tool,
            start_learning_session_tool, end_learning_session_tool, record_progress_tool,
            get_user_progress_tool, store_user_preference_tool, get_user_preferences_tool,
            remember_conversation_context_tool, get_conversation_context_tool
        ]
    }
    
    # Try each model with retry logic
    for model in model_options:
        print(f"🔄 Trying model: {model}")
        
        for attempt in range(3):  # Try up to 3 times per model
            try:
                print(f"   Attempt {attempt + 1}/3...")
                
                agent = LlmAgent(
                    model=model,
                    **agent_config
                )
                
                print(f"✅ Successfully created agent with model: {model}")
                return agent
                
            except Exception as e:
                error_msg = str(e)
                print(f"   ❌ Attempt {attempt + 1} failed: {error_msg}")
                
                # Check if it's a model overload error
                if "overloaded" in error_msg.lower() or "503" in error_msg or "unavailable" in error_msg.lower():
                    if attempt < 2:  # Not the last attempt
                        wait_time = (2 ** attempt) + random.uniform(0, 1)  # Exponential backoff with jitter
                        print(f"   ⏳ Model overloaded, waiting {wait_time:.1f}s before retry...")
                        time.sleep(wait_time)
                    else:
                        print(f"   ⚠️ Model {model} consistently overloaded, trying next model...")
                        break
                else:
                    # Different error, don't retry this model
                    print(f"   ⚠️ Different error with {model}, trying next model...")
                    break
    
    # If all models fail, create a basic agent without tools
    print("⚠️ All models failed, creating basic agent...")
    try:
        basic_agent = LlmAgent(
            model='gemini-2.5-pro',  # Most advanced model
            name='root_agent',
            description='Personal AI Tutor (Basic Mode)',
            instruction='You are a helpful educational assistant. Provide clear explanations and guidance.',
            tools=[]  # No tools in basic mode
        )
        print("✅ Created basic agent as fallback")
        return basic_agent
    except Exception as e:
        print(f"❌ Even basic agent failed: {e}")
        raise Exception("Unable to create any agent. All models are unavailable.")

# Create the agent with resilience
root_agent = create_resilient_agent()
