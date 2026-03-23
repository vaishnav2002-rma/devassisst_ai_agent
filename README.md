# DevAssist AI Agent

An AI-powered developer assistant that helps with:
- Code understanding  
- Debugging  
- Documentation generation  
- Test case creation  

Built using the **latest Google Gemini SDK (`google.genai`)**, this project demonstrates a **modular AI agent architecture** designed for scalability and extensibility.

---

# Features

 Explain code logic  
 Detect and fix errors  
 Generate Python docstrings  
 Create pytest test cases  
 Modular agent + tools architecture  
 Extensible with future capabilities (memory, formatting, automation)

---

# Project Structure
devassist-ai-agent/
│
├── main.py # Entry point (CLI interface)
├── requirements.txt # Dependencies
├── .env # API key
│
├── config/
│ └── settings.py # Gemini client configuration
│
├── agent/
│ ├── core.py # Agent orchestration logic
│ ├── router.py # Task classification
│ ├── llm.py # LLM interaction layer
│ └── memory.py # (Pseudocode) Context memory
│
├── tools/
│ ├── code_reader.py # Code explanation
│ ├── debugger.py # Debugging
│ ├── doc_generator.py # Documentation generation
│ ├── test_generator.py # Test generation
│ └── formatter.py # (Pseudocode) Code formatting
│
├── prompts/
│ ├── explain_prompt.txt
│ ├── debug_prompt.txt
│ ├── doc_prompt.txt
│ └── test_prompt.txt
│
├── utils/
│ ├── helpers.py # Prompt loader
│ ├── logger.py # (Pseudocode) Logging system
│ └── file_utils.py # File handling utilities
│
├── examples/ # Sample inputs
├── tests/ # Basic unit tests
└── docs/ # Documentation
---
# How It Works (Simple Flow)
User Input
↓
Router (detects task)
↓
Tool (debug / explain / doc / test)
↓
LLM (Gemini API)
↓
Response
---

---

# Core Components Explained

## 1. Agent (`agent/`)
- Central brain of the system
- Decides what action to take
- Coordinates tools and LLM

## 2. Router (`router.py`)
- Classifies user input into:
  - Debugging
  - Documentation
  - Testing
  - Explanation

## 3. Tools (`tools/`)
Each tool handles a specific task:
- `debugger.py` → Fix errors  
- `code_reader.py` → Explain code  
- `doc_generator.py` → Generate docstrings  
- `test_generator.py` → Create tests  

## 4. LLM Layer (`llm.py`)
- Handles communication with Gemini API
- Keeps LLM logic separate from business logic

## 5. Prompts (`prompts/`)
- Stores reusable prompt templates
- Improves maintainability and clarity

---

# How to Run

## 1. Install dependencies
pip install -r requirements.txt

## 2. Add API key
GEMINI_API_KEY=your_api_key_here

## 3. Run the agent
python main.py

# Example Usage

### Input: 
Fix this error:
print(10/0)
### Output:
- Error explanation  
- Fixed code  
- Suggested improvement  

---

# Role of Pseudocode in This Project

Some files (e.g., `memory.py`, `formatter.py`, `logger.py`) contain **pseudocode instead of full implementations**.

This is intentional and demonstrates:

## 1. Scalability Design
The system is designed to support future features such as:
- Context-aware conversations (memory)
- Automatic code formatting
- Advanced logging and monitoring

---

## 2. Separation of Concerns
Each module has a clearly defined responsibility:
- Memory → context handling  
- Formatter → code cleanup  
- Logger → observability  

This ensures the system can grow without breaking existing functionality.

---

## 3. Easy Future Implementation

### Example: Memory Scaling

Current (pseudocode):
store previous interactions
return last N interactions


Future implementation:
- Use Redis / database
- Add session-based context
- Enable multi-turn conversations

---

### Example: Formatter Scaling

Current:
apply black or autopep8

Future:
- Auto-fix entire codebase
- Integrate with CI/CD pipelines
- Enforce coding standards

---

### Example: Logger Scaling

Current:
log messages


Future:
- Track agent decisions
- Monitor failures
- Integrate with observability tools

---

# 🚀 Why This Architecture Matters

This project follows **real-world AI agent design principles**:

✔ Modular architecture  
✔ Tool-based execution  
✔ LLM abstraction layer  
✔ Prompt engineering separation  
✔ Extensibility for future features  

---

# 📈 Future Enhancements

- File-level code analysis  
- GitHub PR review agent  
- Multi-file reasoning  
- CI/CD integration  
- Voice-based developer assistant  

---

# 🏁 Conclusion

DevAssist AI Agent demonstrates how AI can:
- Improve developer productivity  
- Automate repetitive tasks  
- Enhance code quality  

The use of **pseudocode for non-critical modules** highlights a **forward-thinking, scalable design**, making the system ready for real-world expansion.

---

# 👨‍💻 Author

Vaishnav  
AI / Software Development Enthusiast
