# Study Mode - Personal AI Tutor

An intelligent, personalized AI tutor powered by Google Gemini 2.5 Pro with comprehensive memory capabilities and educational tools.

## 🎯 Features

### 🧠 **Memory System**
- **User Profile Management** - Create and manage student profiles
- **Learning Session Tracking** - Track study sessions and progress
- **Progress Recording** - Monitor mastery levels and learning outcomes
- **Conversation Context** - Remember context across sessions for personalized responses

### 📚 **Educational Tools**
- **Content Fetcher** - Structured educational content with examples and formulas
- **Quiz Generator** - Generate practice questions with solutions
- **Progress Tracker** - Analyze learning progress and provide recommendations
- **Hint Explainer** - Step-by-step hints and explanations
- **Resource Search** - Find educational materials and resources

### 🔍 **Search Integration**
- **Google Search** - Access to real-time information and current data

### 🛡️ **Reliability Features**
- **Model Fallback System** - Automatic fallback to available models
- **Retry Logic** - Exponential backoff with jitter for handling overloads
- **Error Handling** - Graceful degradation and comprehensive error management

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Google AI API key

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/work-yugtilva/Study-Mode-Using-Gemini-Google-ADK-.git
   cd Study-Mode-Using-Gemini-Google-ADK-
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up Google AI API**
   - Get your API key from [Google AI Studio](https://makersuite.google.com/app/apikey)
   - Set the environment variable:
     ```bash
     export GOOGLE_API_KEY="your-api-key-here"
     ```

4. **Run the demo**
   ```bash
   python demo.py
   ```

## 📖 Usage

### Basic Usage

```python
from my_agent.agent import root_agent

# Start a conversation with the AI tutor
response = root_agent.run("Hello! I'm a high school student studying calculus.")
print(response)
```

### Memory System Usage

```python
from memory_system import create_user_profile, start_learning_session, record_progress

# Create a user profile
user_id = create_user_profile("Alice", "alice@example.com", "high school")

# Start a learning session
session_id = start_learning_session(user_id, "Calculus", "derivatives, integrals")

# Record progress
record_progress(user_id, "Calculus", 0.7, 8, 10, "chain rule", "basic derivatives")
```

## 🏗️ Project Structure

```
Study-Mode-Using-Gemini-Google-ADK-/
├── my_agent/
│   ├── __init__.py
│   └── agent.py          # Main agent implementation
├── memory_system.py      # Memory system implementation
├── demo.py              # Demo script
├── setup.py             # Setup script
├── requirements.txt      # Python dependencies
├── .gitignore          # Git ignore rules
├── LICENSE             # MIT License
└── README.md           # This file
```

## 🔧 Configuration

The agent automatically handles model selection with the following priority:

1. **gemini-2.5-pro** (Preferred - Most advanced)
2. **gemini-2.0-flash** (Fallback 1 - Fast and reliable)
3. **gemini-1.5-flash** (Fallback 2 - Good performance)
4. **gemini-1.5-pro** (Fallback 3 - Capable model)
5. **gemini-1.0-pro** (Fallback 4 - Most stable)

## 📊 Available Tools

The agent has access to **17 tools**:

### Memory Tools (11)
- `create_user_profile` - Create new user profiles
- `get_user_profile` - Retrieve user profile data
- `update_user_profile` - Update user information
- `start_learning_session` - Start tracking learning sessions
- `end_learning_session` - End learning sessions
- `record_progress` - Record learning progress
- `get_user_progress` - Get progress records
- `store_user_preference` - Store user preferences
- `get_user_preferences` - Retrieve user preferences
- `remember_conversation_context` - Store conversation context
- `get_conversation_context` - Retrieve conversation context

### Educational Tools (5)
- `content_fetcher` - Generate educational content
- `quiz_generator` - Create practice quizzes
- `progress_tracker` - Analyze learning progress
- `hint_explainer` - Provide step-by-step hints
- `resource_search` - Find educational resources

### Search Tools (1)
- `google_search` - Access real-time information

## 🧪 Testing

Run the comprehensive demo to see all features in action:

```bash
python demo.py
```

This will demonstrate:
- User profile creation and management
- Learning session tracking
- Progress recording
- Conversation context memory
- Agent integration with all tools

## 📝 Data Storage

The memory system stores data in JSON format in the `user_data/` directory:
- User profiles and preferences
- Learning sessions and progress
- Conversation context
- Progress summaries

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Google Gemini AI for providing the powerful language model
- Google ADK for the agent development framework
- The open-source community for inspiration and tools

## 📞 Support

If you encounter any issues or have questions:

1. Check the [Issues](https://github.com/work-yugtilva/Study-Mode-Using-Gemini-Google-ADK-/issues) page
2. Create a new issue with detailed information
3. Include error messages and steps to reproduce

---

**Built with ❤️ for personalized education**
