"""
Enhanced Code Generation Engine (ECGE) for JARVIS AI Hub Self-Development Module

This module provides advanced functionality for generating, modifying, and optimizing code
autonomously based on high-level objectives, learned patterns, and real-time feedback.
It integrates deeply with other self-development components for continuous improvement.
"""

import os
import json
import logging
from typing import Dict, List, Optional, Any
from openai import OpenAI
from datetime import datetime
import ast
import difflib

logger = logging.getLogger(__name__)

class EnhancedCodeGenerationEngine:
    """
    The Enhanced Code Generation Engine is responsible for synthesizing new code,
    modifying existing code, and optimizing it based on instructions, contextual knowledge,
    and feedback from validation and performance analysis.
    """
    
    def __init__(self, knowledge_repository=None, code_analyzer=None, validation_framework=None, performance_analyzer=None):
        """
        Initialize the Enhanced Code Generation Engine.
        
        Args:
            knowledge_repository: Reference to the Knowledge & Learning Repository
            code_analyzer: Reference to the Code Analysis & Evaluation Unit
            validation_framework: Reference to the Advanced Validation Framework
            performance_analyzer: Reference to the Performance Analyzer
        """
        self.client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))  # Uses environment variables for API key
        self.MODEL_MAP = {
            "complex": "gpt-4",  # For code generation, modification, and complex analysis
            "simple": "gpt-3.5-turbo", # For planning, research query generation, and simple analysis
            "default": "gpt-3.5-turbo"
        }

        self.knowledge_repository = knowledge_repository
        self.code_analyzer = code_analyzer
        self.validation_framework = validation_framework
        self.performance_analyzer = performance_analyzer
        self.generation_history = []
        
        # Code generation templates (can be dynamically loaded from KLR)
        self.templates = {
            'skill': self._load_template('skill_template.py'),
            'api_endpoint': self._load_template('api_endpoint_template.py'),
            'utility_function': self._load_template('utility_function_template.py'),
            'test_case': self._load_template('test_case_template.py'),
            'optimization_strategy': self._load_template('optimization_strategy_template.py')
        }
        
        logger.info("Enhanced Code Generation Engine initialized")

    def _load_template(self, template_name: str) -> str:
        """
        Loads a code template, ideally from the Knowledge Repository.
        For now, returns a placeholder.
        """
        # In a real scenario, this would fetch from KLR or a templates directory
        return f"""
# Template for {template_name}
# Objective: {{objective}}
# Context: {{context}}

# Your generated code here
"""
    
    def generate_code(self, objective: str, code_type: str = "auto", 
                       context: Dict[str, Any] = None, 
                       optimization_goal: Optional[str] = None) -> Dict[str, Any]:
        model_key = "complex" if code_type in ["skill", "api_endpoint", "optimization_strategy"] else "simple"
        model_to_use = self.MODEL_MAP.get(model_key, self.MODEL_MAP["default"])
        

        """
        Generate code based on a high-level objective, with optional optimization goals.
        
        Args:
            objective: Natural language description of what the code should do
            code_type: Type of code to generate (skill, api_endpoint, utility_function, test_case, optimization_strategy, auto)
            context: Additional context including existing code, dependencies, etc.
            optimization_goal: Specific goal for code optimization (e.g., "reduce memory usage", "improve execution speed")
            
        Returns:
            Dictionary containing generated code, metadata, and analysis
        """
        try:
            logger.info(f"Generating code for objective: {objective} (Type: {code_type}, Opt Goal: {optimization_goal})")
            
            # Determine code type if auto
            if code_type == "auto":
                code_type = self._determine_code_type(objective)
            
            # Prepare context for generation
            generation_context = self._prepare_context(objective, code_type, context, optimization_goal)
            
            # Generate code using LLM
            generated_code = self._generate_with_llm(generation_context, model_to_use)
            
            # Post-process and validate
            result = self._post_process_code(generated_code, code_type, objective)
            
            # Store in generation history
            self._record_generation(objective, code_type, result)
            
            logger.info(f"Successfully generated {code_type} code")
            return result
            
        except Exception as e:
            logger.error(f"Code generation failed: {str(e)}")
            return {
                'success': False,
                'error': str(e),
                'code': None,
                'metadata': {}
            }
    
    def modify_code(self, existing_code: str, modification_objective: str,
                   file_path: str = None, 
                   optimization_goal: Optional[str] = None) -> Dict[str, Any]:
        """
        Modify existing code based on a specific objective, with optional optimization goals.
        
        Args:
            existing_code: The current code to be modified
            modification_objective: What changes should be made
            file_path: Path to the file being modified (for context)
            optimization_goal: Specific goal for code optimization
            
        Returns:
            Dictionary containing modified code and change analysis
        """
        try:
            logger.info(f"Modifying code: {modification_objective} (Opt Goal: {optimization_goal})")
            
            # Analyze existing code
            code_analysis = self.code_analyzer.analyze_code(existing_code, 'python') if self.code_analyzer else self._analyze_existing_code_fallback(existing_code)
            
            # Prepare modification context
            modification_context = {
                'existing_code': existing_code,
                'objective': modification_objective,
                'analysis': code_analysis,
                'file_path': file_path,
                'optimization_goal': optimization_goal
            }
            
            # Generate modifications using LLM
            modified_code = self._modify_with_llm(modification_context)
            
            # Analyze changes
            change_analysis = self._analyze_changes(existing_code, modified_code)
            
            result = {
                'success': True,
                'original_code': existing_code,
                'modified_code': modified_code,
                'changes': change_analysis,
                'objective': modification_objective,
                'timestamp': datetime.now().isoformat()
            }
            
            # Record modification
            self._record_modification(modification_objective, result)
            
            logger.info("Code modification completed successfully")
            return result
            
        except Exception as e:
            logger.error(f"Code modification failed: {str(e)}")
            return {
                'success': False,
                'error': str(e),
                'original_code': existing_code,
                'modified_code': None
            }
    
    def generate_skill(self, skill_name: str, description: str, 
                      parameters: Dict[str, Any] = None) -> Dict[str, Any]:
        """
        Generate a new JARVIS skill with schema and implementation.
        
        Args:
            skill_name: Name of the skill to generate
            description: Description of what the skill should do
            parameters: Expected parameters for the skill
            
        Returns:
            Dictionary containing skill code, schema, and metadata
        """
        try:
            logger.info(f"Generating skill: {skill_name}")
            
            # Generate skill schema
            schema = self._generate_skill_schema(skill_name, description, parameters)
            
            # Generate skill implementation
            implementation = self._generate_skill_implementation(skill_name, description, schema)
            
            # Generate test cases
            tests = self._generate_skill_tests(skill_name, schema, implementation)
            
            result = {
                'success': True,
                'skill_name': skill_name,
                'schema': schema,
                'implementation': implementation,
                'tests': tests,
                'description': description,
                'timestamp': datetime.now().isoformat()
            }
            
            logger.info(f"Successfully generated skill: {skill_name}")
            return result
            
        except Exception as e:
            logger.error(f"Skill generation failed: {str(e)}")
            return {
                'success': False,
                'error': str(e),
                'skill_name': skill_name
            }
    
    def _determine_code_type(self, objective: str) -> str:
        """Determine the type of code to generate based on the objective."""
        objective_lower = objective.lower()
        
        if any(keyword in objective_lower for keyword in ['skill', 'capability', 'functionality']):
            return 'skill'
        elif any(keyword in objective_lower for keyword in ['api', 'endpoint', 'route']):
            return 'api_endpoint'
        elif any(keyword in objective_lower for keyword in ['test', 'testing', 'verify', 'bug']):
            return 'test_case'
        elif any(keyword in objective_lower for keyword in ['optimize', 'performance', 'efficiency', 'speed', 'memory']):
            return 'optimization_strategy'
        else:
            return 'utility_function'
    
    def _prepare_context(self, objective: str, code_type: str, context: Dict[str, Any], optimization_goal: Optional[str]) -> Dict[str, Any]:
        """Prepare context for code generation."""
        generation_context = {
            'objective': objective,
            'code_type': code_type,
            'template': self.templates.get(code_type, ''),
            'timestamp': datetime.now().isoformat()
        }
        
        if context:
            generation_context.update(context)
        
        if optimization_goal:
            generation_context['optimization_goal'] = optimization_goal

        # Add relevant knowledge from repository
        if self.knowledge_repository:
            relevant_patterns = self.knowledge_repository.get_relevant_patterns(objective)
            generation_context['patterns'] = relevant_patterns
            relevant_best_practices = self.knowledge_repository.get_best_practices(code_type)
            generation_context['best_practices'] = relevant_best_practices
        
        return generation_context
    
    def _generate_with_llm(self, context: Dict[str, Any], model: str) -> str:
        """
        Generate code using the LLM, incorporating advanced context and optimization goals.
        """
        prompt = self._build_generation_prompt(context)
        
        response = self.client.chat.completions.create(
            model=model, # Using a powerful model for code generation
            messages=[
                {"role": "system", "content": "You are an expert software engineer specializing in Python and JavaScript development. Generate clean, well-documented, efficient, and secure code. Prioritize modularity, testability, and adherence to best practices."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.4, # Slightly higher temperature for creativity in code generation
            max_tokens=3000 # Increased token limit for more comprehensive code
        )
        
        return response.choices[0].message.content
    
    def _modify_with_llm(self, context: Dict[str, Any]) -> str:
        """
        Modify code using the LLM, incorporating advanced context and optimization goals.
        """
        prompt = self._build_modification_prompt(context)
        
        response = self.client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": "You are an expert software engineer. Modify the provided code according to the specified objective while maintaining code quality, compatibility, and optimizing for the given goal."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3, # Balanced temperature for modification
            max_tokens=3000
        )
        
        return response.choices[0].message.content
    
    def _build_generation_prompt(self, context: Dict[str, Any]) -> str:
        """
        Build the prompt for code generation, including detailed requirements and context.
        """
        prompt = f"""
Generate {context['code_type']} code for the following objective:

Objective: {context['objective']}

Requirements:
- Write clean, well-documented Python code (or JavaScript if specified)
- Follow PEP 8 style guidelines (or ESLint for JS)
- Include comprehensive error handling and logging
- Add detailed docstrings and comments
- Ensure code is modular, reusable, and scalable
- Implement security best practices to prevent common vulnerabilities
- Consider performance implications and optimize where appropriate

Template (if applicable):
{context.get('template', 'No specific template')}

Additional Context:
Existing patterns: {json.dumps(context.get('patterns', {}), indent=2)}
Best practices: {json.dumps(context.get('best_practices', {}), indent=2)}

Optimization Goal: {context.get('optimization_goal', 'N/A')}\n

Please provide only the code without additional explanations, enclosed in a markdown code block (e.g., ```python\n...\n```).
"""
        return prompt
    
    def _build_modification_prompt(self, context: Dict[str, Any]) -> str:
        """
        Build the prompt for code modification, including detailed requirements and context.
        """
        prompt = f"""
Modify the following code according to the specified objective:

Objective: {context['objective']}

Current Code:
```python
{context['existing_code']}
```

Requirements:
- Maintain existing functionality unless explicitly changing it
- Follow the same coding style and patterns
- Add appropriate comments for changes
- Ensure backward compatibility where possible
- Handle edge cases and errors appropriately
- Implement security best practices for modifications
- Optimize for the given goal if specified

File Path: {context.get('file_path', 'Unknown')}

Optimization Goal: {context.get("optimization_goal", "N/A")}\n

Please provide only the modified code without additional explanations, enclosed in a markdown code block (e.g., ```python\n...\n```).
"""
        return prompt
    
    def _post_process_code(self, generated_code: str, code_type: str, objective: str) -> Dict[str, Any]:
        """
        Post-process and validate generated code using the Advanced Validation Framework.
        """
        # Extract code from markdown if present
        extracted_code = self._extract_code_from_markdown(generated_code)
        
        # Perform advanced validation
        validation_result = {"passed": False, "issues": ["Validation Framework not available"]}
        if self.validation_framework:
            validation_result = self.validation_framework.validate_code(extracted_code, language='python', validation_level='comprehensive')
        
        return {
            'success': validation_result['passed'],
            'code': extracted_code,
            'code_type': code_type,
            'objective': objective,
            'validation': validation_result,
            'timestamp': datetime.now().isoformat(),
            'metadata': {
                'lines_of_code': len(extracted_code.split('\n')),
                'estimated_complexity': self._estimate_complexity(extracted_code)
            }
        }
    
    def _extract_code_from_markdown(self, text: str, language: str = 'python') -> str:
        """
        Extracts code from a markdown code block.
        """
        pattern = re.compile(rf'```(?:{language})?\n(.*?)\n```', re.DOTALL)
        match = pattern.search(text)
        if match:
            return match.group(1).strip()
        return text.strip() # Return original if no markdown block found

    def _estimate_complexity(self, code: str) -> str:
        """
        Estimate code complexity based on simple heuristics or Code Analyzer if available.
        """
        if self.code_analyzer:
            analysis = self.code_analyzer.analyze_code(code, 'python')
            complexity_score = analysis.get('metrics', {}).get('cyclomatic_complexity', 0)
            if complexity_score < 5: return 'low'
            elif complexity_score < 15: return 'medium'
            else: return 'high'
        else:
            lines = len(code.split('\n'))
            if lines < 10: return 'low'
            elif lines < 50: return 'medium'
            else: return 'high'
    
    def _analyze_existing_code_fallback(self, code: str) -> Dict[str, Any]:
        """
        Fallback analysis if Code Analyzer is not available.
        """
        analysis = {
            'lines_of_code': len(code.split('\n')),
            'functions': [],
            'classes': [],
            'imports': [],
            'complexity': self._estimate_complexity(code)
        }
        
        lines = code.split('\n')
        for line in lines:
            line = line.strip()
            if line.startswith('def '):
                func_name = line.split('(')[0].replace('def ', '')
                analysis['functions'].append(func_name)
            elif line.startswith('class '):
                class_name = line.split('(')[0].replace('class ', '').replace(':', '')
                analysis['classes'].append(class_name)
            elif line.startswith('import ') or line.startswith('from '):
                analysis['imports'].append(line)
        
        return analysis
    
    def _analyze_changes(self, original: str, modified: str) -> Dict[str, Any]:
        """
        Analyze the changes between original and modified code using difflib.
        """
        diff = difflib.unified_diff(original.splitlines(keepends=True), 
                                    modified.splitlines(keepends=True), 
                                    fromfile='original', tofile='modified')
        diff_lines = list(diff)
        
        lines_added = sum(1 for line in diff_lines if line.startswith('+') and not line.startswith('+++'))
        lines_removed = sum(1 for line in diff_lines if line.startswith('-') and not line.startswith('---'))
        
        return {
            'lines_added': lines_added,
            'lines_removed': lines_removed,
            'original_length': len(original.split('\n')),
            'modified_length': len(modified.split('\n')),
            'change_ratio': (lines_added + lines_removed) / max(len(original.split('\n')), 1),
            'diff': ''.join(diff_lines)
        }
    
    def _generate_skill_schema(self, skill_name: str, description: str, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate JSON schema for a new skill using LLM.
        """
        prompt = f"""
        Generate a JSON schema for a JARVIS AI Hub skill.

        Skill Name: {skill_name}
        Description: {description}
        Parameters: {json.dumps(parameters) if parameters else 'None'}

        The schema should include 'name', 'version', 'description', 'action', 'keywords', and 'parameters'.
        Parameters should be defined with 'type', 'description', and 'required' fields.

        Please provide only the JSON schema.
        """
        response = self.client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": "You are an expert in designing robust and clear JSON schemas for AI skills."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.2,
            max_tokens=500
        )
        try:
            return json.loads(self._extract_code_from_markdown(response.choices[0].message.content, 'json'))
        except json.JSONDecodeError:
            logger.error("Failed to decode JSON from LLM response for skill schema.")
            return {"name": skill_name, "version": "1.0", "description": description, "action": skill_name.lower().replace(' ', '_'), "keywords": [skill_name.lower()], "parameters": parameters or {}}
    
    def _generate_skill_implementation(self, skill_name: str, description: str, schema: Dict[str, Any]) -> str:
        """
        Generate Python implementation for a skill using LLM.
        """
        prompt = f"""
        Generate a Python skill implementation for JARVIS AI Hub.

        Skill Name: {skill_name}
        Description: {description}
        Schema: {json.dumps(schema, indent=2)}

        The skill should:
        1. Be a Python class named '{skill_name.replace(' ', '')}Skill'.
        2. Have an 'execute(input_data: dict) -> dict' method.
        3. Include proper error handling and logging.
        4. Return a dictionary with 'response' and 'success' keys.
        5. Follow the existing JARVIS skill pattern (e.g., use logging, clear docstrings).
        6. Validate input_data against the provided schema.

        Please provide only the Python code, enclosed in a markdown code block.
        """
        
        response = self.client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": "You are an expert Python developer for AI systems."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.5,
            max_tokens=1500
        )
        return self._extract_code_from_markdown(response.choices[0].message.content, 'python')

    def _generate_skill_tests(self, skill_name: str, schema: Dict[str, Any], implementation: str) -> str:
        """
        Generate Python unit tests for a skill using LLM.
        """
        prompt = f"""
        Generate Python unit tests using the 'pytest' framework for the following JARVIS AI Hub skill.

        Skill Name: {skill_name}
        Schema: {json.dumps(schema, indent=2)}
        Implementation:
        ```python
        {implementation}
        ```

        The tests should:
        1. Cover successful execution with valid inputs.
        2. Cover error handling with invalid or missing inputs.
        3. Mock external dependencies if necessary.
        4. Ensure the skill returns the expected structure ('response', 'success').

        Please provide only the Python code for the tests, enclosed in a markdown code block.
        """
        response = self.client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": "You are an expert Python test engineer."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.5,
            max_tokens=1000
        )
        return self._extract_code_from_markdown(response.choices[0].message.content, 'python')

    def _record_generation(self, objective: str, code_type: str, result: Dict[str, Any]):
        """
        Records the code generation event in history and knowledge repository.
        """
        record = {
            'objective': objective,
            'code_type': code_type,
            'result': result,
            'timestamp': datetime.now().isoformat()
        }
        self.generation_history.append(record)
        if self.knowledge_repository:
            self.knowledge_repository.add_code_generation_event(record)

    def _record_modification(self, objective: str, result: Dict[str, Any]):
        """
        Records the code modification event in history and knowledge repository.
        """
        record = {
            'objective': objective,
            'result': result,
            'timestamp': datetime.now().isoformat()
        }
        self.generation_history.append(record) # Using same history for now
        if self.knowledge_repository:
            self.knowledge_repository.add_code_modification_event(record)


import re


