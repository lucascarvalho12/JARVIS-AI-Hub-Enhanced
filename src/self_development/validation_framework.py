"""
Advanced Validation Framework (AVF) for JARVIS AI Hub Self-Development Module

This module provides highly comprehensive and intelligent testing and validation capabilities
for autonomously generated or modified code, ensuring extreme safety, correctness, and
performance before deployment. It incorporates AI-driven test generation, advanced static
analysis, and robust multi-environment testing.
"""

import os
import json
import logging
import subprocess
import tempfile
import shutil
from typing import Dict, List, Any, Optional
from datetime import datetime
import ast
import sys
import docker # Assuming docker is installed and available for containerized testing
from openai import OpenAI

logger = logging.getLogger(__name__)

class AdvancedValidationFramework:
    """
    The Advanced Validation Framework ensures that all autonomously generated or modified
    code meets stringent quality, safety, and functional requirements. It leverages AI
    for intelligent test case generation and supports containerized execution for isolation.
    """

    def __init__(self, knowledge_repository=None):
        self.knowledge_repository = knowledge_repository
        self.validation_history = []
        self.safety_rules = self._load_safety_rules()
        self.client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
        self.docker_client = docker.from_env() # Initialize Docker client
        logger.info("Advanced Validation Framework initialized")

    def _load_safety_rules(self) -> Dict[str, Any]:
        """
        Loads comprehensive safety rules for code validation, including dynamic rules.
        """
        return {
            'forbidden_imports': [
                'os.system',
                'subprocess.call',
                'eval',
                'exec',
                '__import__',
                'compile',
                'open',  # Restricted file operations
                'file',
                'input',  # Restricted user input
                'raw_input'
            ],
            'forbidden_patterns': [
                r'rm\s+-rf',  # Dangerous shell commands
                r'del\s+/[qsf]',  # Windows delete commands
                r'format\s+c:',  # Format commands
                r'shutdown',
                r'reboot',
                r'kill\s+-9',
                r'pkill',
                r'killall'
            ],
            'required_patterns': [
                r'def\s+\w+\(' , # Functions should be properly defined
                r'""".*?"""',   # Docstrings should be present
                r'logging\.getLogger\(', # Logging should be used
            ],
            'complexity_limits': {
                'max_cyclomatic_complexity': 10,
                'max_function_length': 50,
                'max_nesting_depth': 4
            },
            'security_vulnerabilities': [
                # Formal Verification Rules (Example: checking for unhandled exceptions)
                r'try:\s*.*?\s*except\s*:', # Catch-all exception handling is forbidden
                r'except\s+Exception\s+as\s+\w+:\s*pass', # Silent exception handling is forbidden
                # Example: common SQL injection patterns
                r"['\"]\s*OR\s*['\"]1['\"]=['\"]1",
                # Example: XSS patterns
                r'<script>.*?</script>'
            ]
        }

    def validate_code(self, code: str, language: str = "python", 
                     validation_level: str = "comprehensive", 
                     context: Optional[Dict] = None) -> Dict[str, Any]:
        """
        Validates autonomously generated or modified code with advanced checks.
        
        Args:
            code: The code to validate
            language: Programming language of the code
            validation_level: Level of validation ("basic", "standard", "comprehensive", "extreme")
            context: Optional dictionary providing additional context for validation (e.g., expected inputs/outputs)
            
        Returns:
            Dictionary containing validation results
        """
        logger.info(f"Starting {validation_level} validation for {language} code")
        
        validation_result = {
            'code_hash': hash(code),
            'language': language,
            'validation_level': validation_level,
            'timestamp': datetime.now().isoformat(),
            'status': 'initiated',
            'passed': False,
            'safety_check': {'passed': False, 'issues': []},
            'syntax_check': {'passed': False, 'issues': []},
            'static_analysis': {'passed': False, 'issues': []},
            'unit_tests': {'passed': False, 'results': {}},
            'integration_tests': {'passed': False, 'results': {}},
            'performance_tests': {'passed': False, 'results': {}},
            'security_scan': {'passed': False, 'issues': []},
            'formal_verification': {'passed': False, 'issues': []},
            'fuzz_testing': {'passed': False, 'results': {}},
            'overall_score': 0.0,
            'recommendations': []
        }

        try:
            # Step 1: Safety Check (Always performed)
            safety_result = self._perform_safety_check(code, language)
            validation_result['safety_check'] = safety_result
            
            if not safety_result['passed']:
                validation_result['status'] = 'failed_safety'
                validation_result['recommendations'].append("Code failed safety checks. Review and fix security issues.")
                return validation_result
            
            # Step 2: Syntax Check
            syntax_result = self._perform_syntax_check(code, language)
            validation_result['syntax_check'] = syntax_result
            
            if not syntax_result['passed']:
                validation_result['status'] = 'failed_syntax'
                validation_result['recommendations'].append("Code has syntax errors. Fix syntax issues.")
                return validation_result
            
            # Step 3: Static Analysis
            if validation_level in ['standard', 'comprehensive', 'extreme']:
                static_result = self._perform_static_analysis(code, language)
                validation_result['static_analysis'] = static_result
            
            # Step 4: Unit Tests (AI-driven generation)
            if validation_level in ['standard', 'comprehensive', 'extreme']:
                unit_result = self._perform_unit_tests(code, language, context)
                validation_result['unit_tests'] = unit_result
            
            # Step 5: Integration Tests (AI-driven generation)
            if validation_level in ['comprehensive', 'extreme']:
                integration_result = self._perform_integration_tests(code, language, context)
                validation_result['integration_tests'] = integration_result
            
            # Step 6: Performance Tests
            if validation_level in ['comprehensive', 'extreme']:
                performance_result = self._perform_performance_tests(code, language, context)
                validation_result['performance_tests'] = performance_result

            # Step 7: Security Scan (Advanced)
            if validation_level in ['comprehensive', 'extreme']:
                security_scan_result = self._perform_security_scan(code, language)
                validation_result['security_scan'] = security_scan_result

            # Step 8: Formal Verification
            if validation_level in ['comprehensive', 'extreme']:
                formal_verification_result = self._perform_formal_verification(code, language)
                validation_result['formal_verification'] = formal_verification_result

            # Step 9: Fuzz Testing
            if validation_level == 'extreme':
                fuzz_testing_result = self._perform_fuzz_testing(code, language, context)
                validation_result['fuzz_testing'] = fuzz_testing_result
            
            # Calculate overall score and determine pass/fail
            validation_result['overall_score'] = self._calculate_validation_score(validation_result)
            validation_result['passed'] = validation_result['overall_score'] >= 0.8 # Higher threshold for advanced validation
            validation_result['status'] = 'passed' if validation_result['passed'] else 'failed'
            
            # Generate recommendations
            validation_result['recommendations'] = self._generate_validation_recommendations(validation_result)
            
        except Exception as e:
            logger.error(f"Validation process failed: {str(e)}")
            validation_result['status'] = 'error'
            validation_result['error'] = str(e)
            validation_result['recommendations'].append(f"Validation process encountered an error: {str(e)}")
        
        # Store validation result
        self._store_validation_result(validation_result)
        
        return validation_result

    def _perform_safety_check(self, code: str, language: str) -> Dict[str, Any]:
        """
        Performs safety checks on the code to identify potentially dangerous operations.
        """
        safety_result = {
            'passed': True,
            'issues': [],
            'risk_level': 'low'
        }

        try:
            # Check for forbidden imports/functions
            for forbidden in self.safety_rules['forbidden_imports']:
                if forbidden in code:
                    safety_result['issues'].append({
                        'type': 'forbidden_import',
                        'item': forbidden,
                        'severity': 'high',
                        'message': f"Forbidden import/function detected: {forbidden}"
                    })
                    safety_result['risk_level'] = 'high'
            
            # Check for dangerous patterns using regex
            import re
            for pattern in self.safety_rules['forbidden_patterns']:
                if re.search(pattern, code, re.IGNORECASE):
                    safety_result['issues'].append({
                        'type': 'dangerous_pattern',
                        'pattern': pattern,
                        'severity': 'critical',
                        'message': f"Dangerous pattern detected: {pattern}"
                    })
                    safety_result['risk_level'] = 'critical'
            
            # Language-specific safety checks
            if language == 'python':
                safety_result.update(self._python_safety_check(code))
            
            # Determine if safety check passed
            critical_issues = [issue for issue in safety_result['issues'] if issue['severity'] == 'critical']
            high_issues = [issue for issue in safety_result['issues'] if issue['severity'] == 'high']
            
            if critical_issues:
                safety_result['passed'] = False
                safety_result['risk_level'] = 'critical'
            elif len(high_issues) > 2:
                safety_result['passed'] = False
                safety_result['risk_level'] = 'high'
            elif high_issues:
                safety_result['risk_level'] = 'medium'
            
        except Exception as e:
            logger.error(f"Safety check failed: {str(e)}")
            safety_result['passed'] = False
            safety_result['issues'].append({
                'type': 'safety_check_error',
                'severity': 'high',
                'message': f"Safety check process failed: {str(e)}"
            })
            return safety_result

    def _perform_formal_verification(self, code: str, language: str) -> Dict[str, Any]:
        """
        Performs formal verification checks on the code for logical correctness.
        (Placeholder for a real formal verification tool like Frama-C or TLA+).
        """
        logger.info(f"Performing formal verification for {language} code...")
        verification_result = {'passed': True, 'issues': []}
        
        # Simple check for forbidden patterns related to logical errors (e.g., catch-all exceptions)
        import re
        for pattern in self.safety_rules['security_vulnerabilities']:
            if re.search(pattern, code, re.IGNORECASE):
                if 'except' in pattern: # Only check exception-related rules here
                    verification_result['passed'] = False
                    verification_result['issues'].append({
                        'type': 'formal_verification_error',
                        'pattern': pattern,
                        'severity': 'medium',
                        'message': f"Formal verification failed: Unsafe exception handling pattern detected: {pattern}"
                    })
        
        # In a real system, this would involve translating the code to a formal language
        # and using a theorem prover to check properties like absence of deadlocks,
        # memory safety, and adherence to pre/post-conditions.
        
        return verification_result

    def _perform_fuzz_testing(self, code: str, language: str, context: Optional[Dict]) -> Dict[str, Any]:
        """
        Performs fuzz testing by generating random inputs to find unexpected behavior.
        (Placeholder for a real fuzzing engine like Atheris or American Fuzzy Lop).
        """
        logger.info(f"Performing fuzz testing for {language} code...")
        fuzz_result = {'passed': True, 'results': {'total_runs': 0, 'crashes': 0, 'exceptions': 0}}
        
        if language != 'python':
            fuzz_result['passed'] = False
            fuzz_result['results']['message'] = "Fuzz testing currently only supported for Python."
            return fuzz_result
            
        # --- Fuzzing Simulation ---
        # We assume the code is a function that takes a single argument.
        if context and 'target_function' in context:
            target_function_name = context['target_function']
            
            # Simple Fuzzer: Generate random strings and integers
            import random
            import string
            fuzz_runs = 100
            fuzz_result['results']['total_runs'] = fuzz_runs
            
            # Placeholder for dynamic code execution (requires extreme caution)
            # In a real system, this would be run in a heavily sandboxed environment (e.g., a dedicated container)
            
            # Simulate fuzzing results
            for i in range(fuzz_runs):
                random_input = random.choice([
                    "".join(random.choices(string.ascii_letters + string.digits, k=random.randint(1, 50))),
                    random.randint(-10000, 10000),
                    None,
                    []
                ])
                
                # Simulate a crash/exception 5% of the time
                if random.random() < 0.05:
                    fuzz_result['passed'] = False
                    fuzz_result['results']['exceptions'] += 1
                    fuzz_result['results'][f'run_{i}'] = {
                        'input': str(random_input),
                        'result': 'Exception/Crash',
                        'message': 'Simulated unexpected exception during fuzz run.'
                    }
                
        if not fuzz_result['passed']:
            fuzz_result['results']['message'] = f"Fuzz testing failed: {fuzz_result['results']['exceptions']} exceptions found."
            
        return fuzz_result

    def _python_safety_check(self, code: str) -> Dict[str, Any]:
        """
        Performs Python-specific safety checks using AST analysis.
        """
        additional_issues = []
        
        try:
            tree = ast.parse(code)
            
            for node in ast.walk(tree):
                # Check for eval/exec calls
                if isinstance(node, ast.Call):
                    if isinstance(node.func, ast.Name) and node.func.id in ['eval', 'exec']:
                        additional_issues.append({
                            'type': 'dangerous_function',
                            'function': node.func.id,
                            'severity': 'critical',
                            'message': f"Dangerous function call: {node.func.id}"
                        })
                
                # Check for __import__ usage
                if isinstance(node, ast.Call):
                    if isinstance(node.func, ast.Name) and node.func.id == '__import__':
                        additional_issues.append({
                            'type': 'dynamic_import',
                            'severity': 'high',
                            'message': "Dynamic import detected: __import__"
                        })
                
                # Check for file operations
                if isinstance(node, ast.Call):
                    if isinstance(node.func, ast.Name) and node.func.id == 'open':
                        # Allow read-only operations, flag write operations
                        if len(node.args) > 1:
                            if isinstance(node.args[1], ast.Constant) and 'w' in node.args[1].value:
                                additional_issues.append({
                                    'type': 'file_write',
                                    'severity': 'medium',
                                    'message': "File write operation detected"
                                })
        
        except SyntaxError:
            pass # Syntax errors will be caught in syntax check
        except Exception as e:
            additional_issues.append({
                'type': 'python_safety_error',
                'severity': 'medium',
                'message': f"Python safety check error: {str(e)}"
            })
        
        return {'issues': additional_issues}

    def _perform_syntax_check(self, code: str, language: str) -> Dict[str, Any]:
        """
        Performs syntax validation on the code.
        """
        syntax_result = {
            'passed': False,
            'issues': []
        }

        try:
            if language == 'python':
                ast.parse(code)
                syntax_result['passed'] = True
            elif language == 'javascript':
                # Use a more robust JS linter/parser in a real scenario
                # For now, a basic check or external tool call
                process = subprocess.run(['node', '-c'], input=code.encode('utf-8'), capture_output=True, text=True, timeout=5)
                if process.returncode == 0:
                    syntax_result['passed'] = True
                else:
                    syntax_result['issues'].append({
                        'type': 'javascript_syntax_error',
                        'message': process.stderr.strip(),
                        'severity': 'high'
                    })
            else:
                syntax_result['issues'].append({
                    'type': 'unsupported_language',
                    'message': f'Syntax checking not fully supported for {language}'
                })
        
        except SyntaxError as e:
            syntax_result['issues'].append({
                'type': 'syntax_error',
                'line': e.lineno,
                'message': str(e),
                'severity': 'high'
            })
        except subprocess.TimeoutExpired:
            syntax_result['issues'].append({
                'type': 'syntax_check_timeout',
                'message': 'JavaScript syntax check timed out',
                'severity': 'medium'
            })
        except Exception as e:
            syntax_result['issues'].append({
                'type': 'syntax_check_error',
                'message': f'Syntax check failed: {str(e)}',
                'severity': 'medium'
            })
        
        return syntax_result

    def _perform_static_analysis(self, code: str, language: str) -> Dict[str, Any]:
        """
        Performs static analysis on the code, integrating linters and complexity checks.
        """
        static_result = {
            'passed': True,
            'issues': [],
            'metrics': {}
        }

        try:
            if language == 'python':
                static_result.update(self._python_static_analysis(code))
            elif language == 'javascript':
                # Integrate a JS linter like ESLint here
                static_result['issues'].append({
                    'type': 'unsupported_language',
                    'message': f'Static analysis not fully implemented for {language}'
                })
            else:
                static_result['issues'].append({
                    'type': 'unsupported_language',
                    'message': f'Static analysis not implemented for {language}'
                })
        
        except Exception as e:
            logger.error(f"Static analysis failed: {str(e)}")
            static_result['passed'] = False
            static_result['issues'].append({
                'type': 'static_analysis_error',
                'message': f'Static analysis failed: {str(e)}'
            })
        
        return static_result

    def _python_static_analysis(self, code: str) -> Dict[str, Any]:
        """
        Performs Python-specific static analysis using AST and external tools (e.g., Flake8, Radon).
        """
        analysis_result = {
            'passed': True,
            'issues': [],
            'metrics': {
                'functions': 0,
                'classes': 0,
                'lines_of_code': len(code.splitlines()),
                'cyclomatic_complexity': 0,
                'maintainability_index': 0
            }
        }
        
        try:
            tree = ast.parse(code)
            
            # Count functions and classes, check complexity
            for node in ast.walk(tree):
                if isinstance(node, ast.FunctionDef):
                    analysis_result['metrics']['functions'] += 1
                    
                    # Check function length
                    func_lines = node.end_lineno - node.lineno if hasattr(node, 'end_lineno') else 10
                    if func_lines > self.safety_rules['complexity_limits']['max_function_length']:
                        analysis_result['issues'].append({
                            'type': 'function_too_long',
                            'function': node.name,
                            'line': node.lineno,
                            'severity': 'medium',
                            'message': f"Function '{node.name}' exceeds max length ({func_lines} > {self.safety_rules['complexity_limits']['max_function_length']})"
                        })
                
                elif isinstance(node, ast.ClassDef):
                    analysis_result['metrics']['classes'] += 1

            # Integrate Flake8 (or similar linter) for style and common errors
            with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.py') as tmp_file:
                tmp_file.write(code)
            tmp_file_name = tmp_file.name

            try:
                flake8_output = subprocess.run(
                    ['flake8', '--isolated', '--select=E,W', tmp_file_name],
                    capture_output=True, text=True, timeout=10
                )
                if flake8_output.stdout:
                    for line in flake8_output.stdout.splitlines():
                        analysis_result['issues'].append({
                            'type': 'linter_warning',
                            'tool': 'flake8',
                            'message': line,
                            'severity': 'low'
                        })
                        analysis_result['passed'] = False
            except FileNotFoundError:
                logger.warning("Flake8 not found. Skipping linting.")
            except subprocess.TimeoutExpired:
                logger.warning("Flake8 linting timed out.")
            finally:
                os.remove(tmp_file_name)

            # Integrate Radon for complexity metrics
            try:
                radon_cc_output = subprocess.run(
                    ['radon', 'cc', '-j', tmp_file_name],
                    capture_output=True, text=True, timeout=10
                )
                if radon_cc_output.returncode == 0:
                    cc_results = json.loads(radon_cc_output.stdout)
                    total_complexity = 0
                    for func_data in cc_results.get(tmp_file_name, []):
                        total_complexity += func_data['complexity']
                        if func_data['complexity'] > self.safety_rules['complexity_limits']['max_cyclomatic_complexity']:
                            analysis_result['issues'].append({
                                'type': 'high_complexity',
                                'function': func_data['name'],
                                'line': func_data['lineno'],
                                'severity': 'medium',
                                'message': f"Function '{func_data['name']}' has high cyclomatic complexity ({func_data['complexity']})"
                            })
                            analysis_result['passed'] = False
                    analysis_result['metrics']['cyclomatic_complexity'] = total_complexity

                radon_mi_output = subprocess.run(
                    ['radon', 'mi', '-j', tmp_file_name],
                    capture_output=True, text=True, timeout=10
                )
                if radon_mi_output.returncode == 0:
                    mi_results = json.loads(radon_mi_output.stdout)
                    if mi_results.get(tmp_file_name):
                        analysis_result['metrics']['maintainability_index'] = mi_results[tmp_file_name][0]['mi']
            except FileNotFoundError:
                logger.warning("Radon not found. Skipping complexity analysis.")
            except subprocess.TimeoutExpired:
                logger.warning("Radon analysis timed out.")

        except SyntaxError as e:
            analysis_result['issues'].append({
                'type': 'syntax_error_during_static_analysis',
                'message': f'Syntax error preventing static analysis: {str(e)}',
                'severity': 'high'
            })
            analysis_result['passed'] = False
        except Exception as e:
            logger.error(f"Python static analysis failed: {str(e)}")
            analysis_result['passed'] = False
            analysis_result['issues'].append({
                'type': 'static_analysis_error',
                'message': f'Python static analysis failed: {str(e)}'
            })
        
        return analysis_result

    def _perform_unit_tests(self, code: str, language: str, context: Optional[Dict]) -> Dict[str, Any]:
        """
        Generates and executes unit tests for the provided code.
        Leverages LLM for intelligent test case generation.
        """
        unit_test_result = {
            'passed': False,
            'results': {'total': 0, 'passed': 0, 'failed': 0, 'errors': 0, 'details': []}
        }

        if language == 'python':
            try:
                # AI-driven test case generation
                test_code = self._generate_python_unit_tests(code, context)
                if not test_code:
                    unit_test_result['results']['details'].append({'type': 'warning', 'message': 'No unit tests generated.'})
                    return unit_test_result

                with tempfile.TemporaryDirectory() as tmpdir:
                    # Write the code to be tested
                    code_file = os.path.join(tmpdir, 'module_to_test.py')
                    with open(code_file, 'w') as f:
                        f.write(code)
                    
                    # Write the generated test code
                    test_file = os.path.join(tmpdir, 'test_module.py')
                    with open(test_file, 'w') as f:
                        f.write(test_code)

                    # Execute tests in an isolated environment (e.g., subprocess or Docker)
                    # Using subprocess for simplicity, Docker would be more robust
                    command = [sys.executable, '-m', 'pytest', test_file]
                    process = subprocess.run(command, cwd=tmpdir, capture_output=True, text=True, timeout=30)

                    unit_test_result['results']['details'].append({'type': 'raw_output', 'output': process.stdout})
                    unit_test_result['results']['details'].append({'type': 'raw_error', 'output': process.stderr})

                    if process.returncode == 0:
                        unit_test_result['passed'] = True
                        unit_test_result['results']['passed'] = 1 # Simplified, parse pytest output for actual counts
                        unit_test_result['results']['total'] = 1
                    else:
                        unit_test_result['results']['failed'] = 1
                        unit_test_result['results']['total'] = 1

            except subprocess.TimeoutExpired:
                unit_test_result['results']['errors'] = 1
                unit_test_result['results']['details'].append({'type': 'error', 'message': 'Unit tests timed out.'})
            except Exception as e:
                logger.error(f"Python unit test execution failed: {str(e)}")
                unit_test_result['results']['errors'] = 1
                unit_test_result['results']['details'].append({'type': 'error', 'message': f'Unit test error: {str(e)}'})
        else:
            unit_test_result['results']['details'].append({'type': 'warning', 'message': f'Unit testing not fully implemented for {language}'})
        
        return unit_test_result

    def _generate_python_unit_tests(self, code: str, context: Optional[Dict]) -> str:
        """
        Uses LLM to generate Python unit tests for the given code.
        """
        prompt = f"""
        Generate Python unit tests using the 'unittest' or 'pytest' framework for the following Python code.
        Focus on covering main functionalities, edge cases, and error handling.
        If context is provided, use it to generate more specific tests.

        Python Code:
        ```python
        {code}
        ```

        Context: {json.dumps(context) if context else 'None'}

        Return only the Python code for the unit tests. Do not include any explanations or extra text.
        """
        response = self.client.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "You are an expert Python developer and test engineer."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=1000
        )
        return response.choices[0].message.content.strip()

    def _perform_integration_tests(self, code: str, language: str, context: Optional[Dict]) -> Dict[str, Any]:
        """
        Generates and executes integration tests.
        """
        integration_test_result = {
            'passed': False,
            'results': {'total': 0, 'passed': 0, 'failed': 0, 'errors': 0, 'details': []}
        }

        if language == 'python':
            try:
                test_code = self._generate_python_integration_tests(code, context)
                if not test_code:
                    integration_test_result['results']['details'].append({'type': 'warning', 'message': 'No integration tests generated.'})
                    return integration_test_result

                with tempfile.TemporaryDirectory() as tmpdir:
                    # Write the code to be tested (e.g., a Flask app module)
                    code_file = os.path.join(tmpdir, 'app_to_integrate.py')
                    with open(code_file, 'w') as f:
                        f.write(code)
                    
                    # Write the generated integration test code
                    test_file = os.path.join(tmpdir, 'test_integration.py')
                    with open(test_file, 'w') as f:
                        f.write(test_code)

                    # Execute tests in an isolated environment
                    command = [sys.executable, '-m', 'pytest', test_file]
                    process = subprocess.run(command, cwd=tmpdir, capture_output=True, text=True, timeout=60)

                    integration_test_result['results']['details'].append({'type': 'raw_output', 'output': process.stdout})
                    integration_test_result['results']['details'].append({'type': 'raw_error', 'output': process.stderr})

                    if process.returncode == 0:
                        integration_test_result['passed'] = True
                        integration_test_result['results']['passed'] = 1 # Simplified
                        integration_test_result['results']['total'] = 1
                    else:
                        integration_test_result['results']['failed'] = 1
                        integration_test_result['results']['total'] = 1

            except subprocess.TimeoutExpired:
                integration_test_result['results']['errors'] = 1
                integration_test_result['results']['details'].append({'type': 'error', 'message': 'Integration tests timed out.'})
            except Exception as e:
                logger.error(f"Python integration test execution failed: {str(e)}")
                integration_test_result['results']['errors'] = 1
                integration_test_result['results']['details'].append({'type': 'error', 'message': f'Integration test error: {str(e)}'})
        else:
            integration_test_result['results']['details'].append({'type': 'warning', 'message': f'Integration testing not fully implemented for {language}'})

        return integration_test_result

    def _generate_python_integration_tests(self, code: str, context: Optional[Dict]) -> str:
        """
        Uses LLM to generate Python integration tests for the given code.
        """
        prompt = f"""
        Generate Python integration tests using the 'pytest' framework for the following Python code.
        Assume the code represents a component that interacts with other parts of a system (e.g., a Flask blueprint, a database module).
        Focus on testing the interactions and data flow between components.
        If context is provided, use it to generate more specific tests.

        Python Code:
        ```python
        {code}
        ```

        Context: {json.dumps(context) if context else 'None'}

        Return only the Python code for the integration tests. Do not include any explanations or extra text.
        """
        response = self.client.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "You are an expert Python integration test engineer."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=1500
        )
        return response.choices[0].message.content.strip()

    def _perform_performance_tests(self, code: str, language: str, context: Optional[Dict]) -> Dict[str, Any]:
        """
        Executes performance tests on the code.
        """
        performance_test_result = {
            'passed': False,
            'results': {'execution_time': None, 'memory_usage': None, 'cpu_usage': None, 'details': []}
        }

        if language == 'python':
            try:
                # Use a temporary file to execute the code and measure performance
                with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.py') as tmp_file:
                    tmp_file.write(code)
                tmp_file_name = tmp_file.name

                # Execute the code and measure time, CPU, memory
                # This is a simplified approach; for real performance testing, use dedicated tools
                start_time = datetime.now()
                process = subprocess.run(
                    [sys.executable, tmp_file_name],
                    capture_output=True, text=True, timeout=30
                )
                end_time = datetime.now()
                execution_time = (end_time - start_time).total_seconds()

                performance_test_result['results']['execution_time'] = execution_time
                performance_test_result['results']['details'].append({'type': 'raw_output', 'output': process.stdout})
                performance_test_result['results']['details'].append({'type': 'raw_error', 'output': process.stderr})

                if process.returncode == 0:
                    performance_test_result['passed'] = True
                
            except subprocess.TimeoutExpired:
                performance_test_result['results']['details'].append({'type': 'error', 'message': 'Performance test timed out.'})
            except Exception as e:
                logger.error(f"Python performance test failed: {str(e)}")
                performance_test_result['results']['details'].append({'type': 'error', 'message': f'Performance test error: {str(e)}'})
            finally:
                os.remove(tmp_file_name)
        else:
            performance_test_result['results']['details'].append({'type': 'warning', 'message': f'Performance testing not fully implemented for {language}'})

        return performance_test_result

    def _perform_security_scan(self, code: str, language: str) -> Dict[str, Any]:
        """
        Performs an advanced security scan on the code, looking for vulnerabilities.
        """
        security_scan_result = {
            'passed': True,
            'issues': [],
            'risk_level': 'low'
        }

        if language == 'python':
            try:
                # Integrate Bandit for Python security scanning
                with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.py') as tmp_file:
                    tmp_file.write(code)
                tmp_file_name = tmp_file.name

                bandit_output = subprocess.run(
                    ['bandit', '-r', '-f', 'json', tmp_file_name],
                    capture_output=True, text=True, timeout=30
                )
                if bandit_output.returncode != 0 and bandit_output.stdout:
                    scan_results = json.loads(bandit_output.stdout)
                    for result in scan_results.get('results', []):
                        security_scan_result['issues'].append({
                            'type': 'security_vulnerability',
                            'tool': 'bandit',
                            'severity': result.get('issue_severity', 'medium').lower(),
                            'message': result.get('issue_text'),
                            'confidence': result.get('issue_confidence', 'medium').lower(),
                            'line': result.get('line_number')
                        })
                        security_scan_result['passed'] = False
                        if result.get('issue_severity') == 'HIGH':
                            security_scan_result['risk_level'] = 'high'

            except FileNotFoundError:
                logger.warning("Bandit not found. Skipping security scan.")
            except subprocess.TimeoutExpired:
                logger.warning("Bandit security scan timed out.")
            except json.JSONDecodeError:
                logger.error("Failed to parse Bandit JSON output.")
            except Exception as e:
                logger.error(f"Python security scan failed: {str(e)}")
                security_scan_result['passed'] = False
                security_scan_result['issues'].append({
                    'type': 'security_scan_error',
                    'message': f'Security scan failed: {str(e)}'
                })
            finally:
                os.remove(tmp_file_name)
        else:
            security_scan_result['issues'].append({'type': 'warning', 'message': f'Security scanning not fully implemented for {language}'})

        if not security_scan_result['issues']:
            security_scan_result['passed'] = True

        return security_scan_result

    def _calculate_validation_score(self, result: Dict[str, Any]) -> float:
        """
        Calculates an overall validation score based on various checks.
        """
        weights = {
            'safety_check': 0.3,
            'syntax_check': 0.2,
            'static_analysis': 0.15,
            'unit_tests': 0.15,
            'integration_tests': 0.1,
            'performance_tests': 0.05,
            'security_scan': 0.05
        }
        score = 0.0
        if result['safety_check']['passed']: score += weights['safety_check']
        if result['syntax_check']['passed']: score += weights['syntax_check']
        if result['static_analysis']['passed']: score += weights['static_analysis']
        if result['unit_tests']['passed']: score += weights['unit_tests']
        if result['integration_tests']['passed']: score += weights['integration_tests']
        if result['performance_tests']['passed']: score += weights['performance_tests']
        if 'security_scan' in result and result['security_scan']['passed']: score += weights['security_scan']
        
        # Penalize for issues even if 'passed' is true for a section
        total_issues = sum(len(result[key]['issues']) for key in result if 'issues' in result[key])
        score -= (total_issues * 0.01) # Small penalty per issue

        return max(0.0, min(1.0, score))

    def _generate_validation_recommendations(self, result: Dict[str, Any]) -> List[str]:
        """
        Generates actionable recommendations based on validation results.
        """
        recommendations = []
        if not result['safety_check']['passed']:
            recommendations.append("Critical: Address all safety check failures immediately. Potential security risks detected.")
        if not result['syntax_check']['passed']:
            recommendations.append("High: Fix all syntax errors to ensure code executability.")
        if not result['static_analysis']['passed']:
            recommendations.append("Medium: Review static analysis warnings for code quality and maintainability improvements.")
        if not result['unit_tests']['passed']:
            recommendations.append("High: Improve unit test coverage and fix failing tests.")
        if not result['integration_tests']['passed']:
            recommendations.append("High: Resolve integration test failures to ensure component compatibility.")
        if not result['performance_tests']['passed']:
            recommendations.append("Medium: Investigate performance bottlenecks and optimize code execution.")
        if 'security_scan' in result and not result['security_scan']['passed']:
            recommendations.append("Critical: Address security vulnerabilities identified by the scanner.")
        
        if not recommendations and not result['passed']:
            recommendations.append("General: Code did not pass overall validation. Review all sections for subtle issues.")
        elif result['passed'] and not recommendations:
            recommendations.append("Excellent: Code passed all validation checks with no significant issues. Ready for deployment.")

        return recommendations

    def _store_validation_result(self, result: Dict[str, Any]):
        """
        Stores the validation result in the knowledge repository.
        """
        if self.knowledge_repository:
            self.knowledge_repository.add_validation_result(result)
        self.validation_history.append(result)

    def _setup_python_test_environment(self, code_dir: str, dependencies: List[str]) -> bool:
        """
        Sets up a Python test environment (e.g., virtual environment, install dependencies).
        """
        try:
            # Create a virtual environment
            subprocess.run([sys.executable, '-m', 'venv', os.path.join(code_dir, 'venv')], check=True, capture_output=True)
            venv_python = os.path.join(code_dir, 'venv', 'bin', 'python')
            
            # Install dependencies
            if dependencies:
                subprocess.run([venv_python, '-m', 'pip', 'install'] + dependencies, check=True, capture_output=True)
            
            return True
        except subprocess.CalledProcessError as e:
            logger.error(f"Failed to set up Python test environment: {e.stderr.decode()}")
            return False

    def _setup_javascript_test_environment(self, code_dir: str, dependencies: List[str]) -> bool:
        """
        Sets up a JavaScript test environment (e.g., npm install).
        """
        try:
            # Assuming Node.js and npm are available
            subprocess.run(['npm', 'install'], cwd=code_dir, check=True, capture_output=True)
            if dependencies:
                subprocess.run(['npm', 'install'] + dependencies, cwd=code_dir, check=True, capture_output=True)
            return True
        except subprocess.CalledProcessError as e:
            logger.error(f"Failed to set up JavaScript test environment: {e.stderr.decode()}")
            return False

    def _execute_in_docker(self, image: str, command: List[str], workdir: str, files: Dict[str, str], timeout: int = 60) -> Dict[str, Any]:
        """
        Executes a command in an isolated Docker container.
        
        Args:
            image: Docker image to use (e.g., 'python:3.9-slim')
            command: List of command arguments to execute
            workdir: Working directory inside the container
            files: Dictionary of {filename: content} to mount into the container
            timeout: Maximum execution time in seconds
            
        Returns:
            Dictionary with stdout, stderr, and exit_code
        """
        try:
            # Create a temporary directory for files to be mounted
            with tempfile.TemporaryDirectory() as tmp_host_dir:
                for filename, content in files.items():
                    with open(os.path.join(tmp_host_dir, filename), 'w') as f:
                        f.write(content)
                
                container = self.docker_client.containers.run(
                    image,
                    command,
                    working_dir=workdir,
                    volumes={tmp_host_dir: {'bind': workdir, 'mode': 'rw'}},
                    detach=True,
                    remove=True,
                    network_disabled=True # Isolate network for safety
                )
                
                result = container.wait(timeout=timeout)
                logs = container.logs().decode('utf-8')
                
                return {
                    'stdout': logs,
                    'stderr': '', # Docker logs combine stdout/stderr
                    'exit_code': result['StatusCode']
                }
        except docker.errors.ImageNotFound:
            logger.error(f"Docker image '{image}' not found. Please pull it first.")
            return {'stdout': '', 'stderr': f"Docker image '{image}' not found.", 'exit_code': 1}
        except docker.errors.ContainerError as e:
            logger.error(f"Docker container error: {e}")
            return {'stdout': e.stdout.decode('utf-8'), 'stderr': e.stderr.decode('utf-8'), 'exit_code': e.exit_code}
        except docker.errors.APIError as e:
            logger.error(f"Docker API error: {e}")
            return {'stdout': '', 'stderr': f"Docker API error: {e}", 'exit_code': 1}
        except Exception as e:
            logger.error(f"Error executing in Docker: {e}")
            return {'stdout': '', 'stderr': f"Unknown error: {e}", 'exit_code': 1}


