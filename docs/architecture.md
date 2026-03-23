# Architecture Overview

Components:
1. Agent Core → controls flow
2. Router → identifies task type
3. Tools → execute specific tasks
4. LLM Layer → communicates with Gemini
5. Utils → helper functions

Flow:
User Input → Router → Tool → LLM → Response