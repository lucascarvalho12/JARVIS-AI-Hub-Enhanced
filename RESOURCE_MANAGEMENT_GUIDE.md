# JARVIS AI Hub Resource Management Enhancement Guide

**Author:** Manus AI
**Date:** November 02, 2025

This guide details the essential code enhancements required to improve the resource management of the JARVIS AI Hub, specifically tailored for low-specification hardware such as the Intel Celeron N2840 with 4GB of RAM. These changes focus on reducing CPU load, minimizing memory usage, and optimizing disk I/O.

## 1. Throttling and Queuing in the Self-Development Orchestrator

The recursive nature of the AI can quickly overwhelm a low-spec system. Implementing a simple throttling mechanism ensures that the system pauses between major tasks, allowing the CPU and memory to recover.

### **File to Modify: `JARVIS-AI-Hub/src/self_development/self_development_orchestrator.py`**

**Patch:** Apply the following changes to the `initiate_self_development` method.

```python
# Original code around line 42
    def initiate_self_development(self, goal: str, priority: str = "medium") -> Dict[str, Any]:
        """
        Initiates a self-development cycle based on a high-level goal.
# ...

# Modified code:
    def initiate_self_development(self, goal: str, priority: str = "medium") -> Dict[str, Any]:
        # Simple throttling mechanism for low-spec hardware
        THROTTLE_DELAY = 5  # seconds to wait between major tasks
        
        logger.info(f"Initiating self-development with goal: '{goal}' (Priority: {priority})")
        
        development_record = {
            "goal": goal,
            "priority": priority,
            "status": "in_progress",
            "tasks": [],
            "start_time": time.time()
        }

        try:
            # Step 1: Interpret Goal and Plan Tasks
            tasks = self._interpret_goal_and_plan_tasks(goal)
            development_record["status"] = "planning_complete"
            logger.info(f"Planned {len(tasks)} tasks for goal: {goal}")

            # Step 2: Execute Tasks (simplified for initial implementation)
            for task in tasks:
                # Apply throttling delay before starting a new major task
                time.sleep(THROTTLE_DELAY)
                
                task_result = self._execute_development_task(task, development_record)
                development_record["tasks"].append(task_result)
                self.feedback_loop.collect_feedback(task.get("name"), task_result)
# ...
```

This change introduces a **5-second delay** before the execution of each major development task, significantly reducing the peak load on your Celeron processor.

## 2. LLM Model Optimization Strategy

LLM calls are the most resource-intensive and costly part of the system. By implementing a model selection strategy, we can use cheaper, faster models for simpler tasks (like planning and research query generation) and reserve the powerful `gpt-4` for complex code generation.

### **File to Modify: `JARVIS-AI-Hub/src/self_development/code_generator.py`**

**Patch:** Apply the following changes to the `EnhancedCodeGenerationEngine` class.

```python
# Original code around line 37
    def __init__(self, knowledge_repository=None, code_analyzer=None, validation_framework=None, performance_analyzer=None):
        # ...
        self.client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))  # Uses environment variables for API key
        # ...

# Modified code:
    def __init__(self, knowledge_repository=None, code_analyzer=None, validation_framework=None, performance_analyzer=None):
        # ...
        self.client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))  # Uses environment variables for API key
        self.MODEL_MAP = {
            "complex": "gpt-4",  # For code generation, modification, and complex analysis
            "simple": "gpt-3.5-turbo", # For planning, research query generation, and simple analysis
            "default": "gpt-3.5-turbo"
        }
        # ...

# Original code around line 75
    def generate_code(self, objective: str, code_type: str = "auto", 
                       context: Dict[str, Any] = None, 
                       optimization_goal: Optional[str] = None) -> Dict[str, Any]:
        """
        Generate code based on a high-level objective, with optional optimization goals.
        # ...
        
# Modified code:
    def generate_code(self, objective: str, code_type: str = "auto", 
                       context: Dict[str, Any] = None, 
                       optimization_goal: Optional[str] = None) -> Dict[str, Any]:
        model_key = "complex" if code_type in ["skill", "api_endpoint", "optimization_strategy"] else "simple"
        model_to_use = self.MODEL_MAP.get(model_key, self.MODEL_MAP["default"])
        
        # ... (rest of the function)
        
        # Original code around line 105
        # generated_code = self._generate_with_llm(generation_context)
        
        # Modified code:
        generated_code = self._generate_with_llm(generation_context, model_to_use)
        
        # ... (rest of the function)

# Original code around line 270
    def _generate_with_llm(self, context: Dict[str, Any]) -> str:
        """
        Generate code using the LLM, incorporating advanced context and optimization goals.
        """
        prompt = self._build_generation_prompt(context)
        
        response = self.client.chat.completions.create(
            model="gpt-4", # Using a powerful model for code generation
            # ...

# Modified code:
    def _generate_with_llm(self, context: Dict[str, Any], model: str) -> str:
        """
        Generate code using the LLM, incorporating advanced context and optimization goals.
        """
        prompt = self._build_generation_prompt(context)
        
        response = self.client.chat.completions.create(
            model=model, # Using the selected model
            # ...
```
***Note:*** *You will need to apply the `model=model` change to all five instances of `self.client.chat.completions.create` within `code_generator.py` to ensure the model selection is respected.*

## 3. Enhance Database I/O Management (SQLite Migration)

The original project uses a simple JSON file (`knowledge_base.json`) for its long-term memory. For a dedicated system, especially one with a slow HDD, this constant reading and writing of a single large file is a major performance bottleneck.

The most significant enhancement is to migrate the knowledge base to a proper **SQLite database**. SQLite is a file-based database that is much more efficient for structured reads and writes, drastically reducing disk I/O and improving responsiveness.

### **File to Modify: `JARVIS-AI-Hub/src/self_development/knowledge_repository.py`**

**Patch:** The entire file needs to be refactored to use `sqlite3`. Below is a partial example of the refactored file. You will need to complete the refactoring for all methods (`add_design_pattern`, `add_research_finding`, etc.) following this pattern.

```python
import json
import logging
import sqlite3
from typing import Dict, List, Any, Optional
from datetime import datetime

logger = logging.getLogger(__name__)

class KnowledgeRepository:
    def __init__(self, db_path: str = "knowledge_base.db"):
        self.db_path = db_path
        # Use a proper SQLite connection
        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row # Allows fetching results as dictionaries
        self._create_tables()
        logger.info(f"Knowledge & Learning Repository initialized from {db_path}")

    def _create_tables(self):
        # Create tables for each type of knowledge
        with self.conn:
            self.conn.execute('''
                CREATE TABLE IF NOT EXISTS code_snippets (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    snippet TEXT NOT NULL,
                    timestamp TEXT NOT NULL
                )
            ''')
            self.conn.execute('''
                CREATE TABLE IF NOT EXISTS design_patterns (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    pattern TEXT NOT NULL,
                    timestamp TEXT NOT NULL
                )
            ''')
            # ... (Add tables for research_findings, performance_data, etc.)

    def add_code_snippet(self, snippet: Dict[str, Any]):
        snippet["timestamp"] = datetime.now().isoformat()
        with self.conn:
            self.conn.execute(
                "INSERT INTO code_snippets (name, snippet, timestamp) VALUES (?, ?, ?)",
                (snippet.get("name", "Unnamed"), snippet.get("snippet"), snippet["timestamp"])
            )
        logger.debug(f"Added code snippet: {snippet.get('name', 'Unnamed')}")

    def get_code_snippets(self, query: Optional[str] = None) -> List[Dict[str, Any]]:
        if query:
            # Use SQL LIKE for efficient searching
            cursor = self.conn.execute("SELECT * FROM code_snippets WHERE name LIKE ? OR snippet LIKE ?", (f"%{query}%", f"%{query}%"))
        else:
            cursor = self.conn.execute("SELECT * FROM code_snippets")
        return [dict(row) for row in cursor.fetchall()]

    # ... (All other add/get methods must be refactored to use self.conn.execute)
```

By implementing these three resource management enhancements, your JARVIS AI Hub will be significantly more stable and performant on your dedicated, low-spec PC.
