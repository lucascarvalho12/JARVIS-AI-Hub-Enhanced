"""
Enhanced Code Generation Engine (ECGE) for JARVIS AI Hub Self-Development Module

This module provides advanced code generation capabilities with reinforcement learning,
semantic understanding, and continuous self-improvement mechanisms.
"""

import os
import json
import logging
import numpy as np
from typing import Dict, List, Optional, Any, Tuple
from openai import OpenAI
from datetime import datetime
import hashlib
import ast
import subprocess
import tempfile
from dataclasses import dataclass
from collections import defaultdict

logger = logging.getLogger(__name__)

@dataclass
class CodeGenerationResult:
    """Structured result from code generation."""
    success: bool
    code: str
    metadata: Dict[str, Any]
    quality_score: float
    performance_metrics: Dict[str, Any]
    validation_results: Dict[str, Any]
    timestamp: str

@dataclass
class LearningFeedback:
    """Feedback for reinforcement learning."""
    code_hash: str
    objective: str
    quality_score: float
    performance_score: float
    user_satisfaction: float
    deployment_success: bool
    error_count: int

class EnhancedCodeGenerator:
    """
    Advanced Code Generation Engine with reinforcement learning and semantic understanding.
    Capable of learning from feedback and continuously improving code quality.
    """
    
    def __init__(self, knowledge_repository=None):
        """Initialize the Enhanced Code Generation Engine."""
        self.client = OpenAI()
        self.knowledge_repository = knowledge_repository
        self.generation_history = []
        self.learning_data = defaultdict(list)
        self.quality_patterns = {}
        self.performance_baselines = {}
        
        # Advanced generation parameters
        self.generation_strategies = {
            'conservative': {'temperature': 0.1, 'top_p': 0.8},
            'balanced': {'temperature': 0.3, 'top_p': 0.9},
            'creative': {'temperature': 0.7, 'top_p': 0.95},
            'experimental': {'temperature': 0.9, 'top_p': 1.0}
        }
        
        # Code quality metrics weights
        self.quality_weights = {
            'syntax_correctness': 0.25,
            'performance': 0.20,
            'readability': 0.15,
            'maintainability': 0.15,
            'security': 0.15,
            'test_coverage': 0.10
        }
        
        logger.info("Enhanced Code Generation Engine initialized with advanced learning capabilities")
    
    def generate_code_advanced(self, objective: str, code_type: str = "auto", 
                              context: Dict[str, Any] = None, 
                              strategy: str = "balanced") -> CodeGenerationResult:
        """
        Advanced code generation with multiple strategies and quality assessment.
        
        Args:
            objective: Natural language description of what the code should do
            code_type: Type of code to generate
            context: Additional context and constraints
            strategy: Generation strategy (conservative, balanced, creative, experimental)
            
        Returns:
            CodeGenerationResult with comprehensive analysis
        """
        try:
            logger.info(f"Advanced code generation for: {objective} (strategy: {strategy})")
            
            # Determine optimal code type if auto
            if code_type == "auto":
                code_type = self._determine_code_type_advanced(objective, context)
            
            # Prepare enhanced context with semantic understanding
            generation_context = self._prepare_enhanced_context(objective, code_type, context, strategy)
            
            # Generate multiple candidates using different approaches
            candidates = self._generate_multiple_candidates(generation_context)
            
            # Evaluate and select best candidate
            best_candidate = self._select_best_candidate(candidates, objective, context)
            
            # Perform comprehensive quality assessment
            quality_assessment = self._assess_code_quality_comprehensive(best_candidate, objective)
            
            # Create structured result
            result = CodeGenerationResult(
                success=True,
                code=best_candidate,
                metadata=generation_context.get('metadata', {}),
                quality_score=quality_assessment['overall_score'],
                performance_metrics=quality_assessment['performance'],
                validation_results=quality_assessment['validation'],
                timestamp=datetime.now().isoformat()
            )
            
            # Store for learning
            self._record_generation_for_learning(objective, result, strategy)
            
            logger.info(f"Advanced code generation completed with quality score: {result.quality_score:.2f}")
            return result
            
        except Exception as e:
            logger.error(f"Advanced code generation failed: {str(e)}")
            return CodeGenerationResult(
                success=False,
                code="",
                metadata={'error': str(e)},
                quality_score=0.0,
                performance_metrics={},
                validation_results={'errors': [str(e)]},
                timestamp=datetime.now().isoformat()
            )
    
    def learn_from_feedback(self, feedback: LearningFeedback):
        """
        Learn from deployment feedback to improve future code generation.
        
        Args:
            feedback: Structured feedback about generated code performance
        """
        try:
            logger.info(f"Learning from feedback for code: {feedback.code_hash}")
            
            # Store feedback in learning data
            self.learning_data[feedback.code_hash].append(feedback)
            
            # Update quality patterns based on feedback
            self._update_quality_patterns(feedback)
            
            # Update performance baselines
            self._update_performance_baselines(feedback)
            
            # Adjust generation strategies based on success patterns
            self._adjust_generation_strategies(feedback)
            
            logger.info("Successfully incorporated feedback into learning system")
            
        except Exception as e:
            logger.error(f"Failed to learn from feedback: {str(e)}")
    
    def generate_full_application(self, requirements: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate a complete application with multiple components.
        
        Args:
            requirements: Comprehensive application requirements
            
        Returns:
            Dictionary containing all generated application components
        """
        try:
            logger.info(f"Generating full application: {requirements.get('name', 'Unnamed')}")
            
            application_components = {
                'backend': {},
                'frontend': {},
                'database': {},
                'tests': {},
                'documentation': {},
                'deployment': {}
            }
            
            # Generate backend components
            if requirements.get('backend_required', True):
                application_components['backend'] = self._generate_backend_application(requirements)
            
            # Generate frontend components
            if requirements.get('frontend_required', True):
                application_components['frontend'] = self._generate_frontend_application(requirements)
            
            # Generate database schema and migrations
            if requirements.get('database_required', True):
                application_components['database'] = self._generate_database_components(requirements)
            
            # Generate comprehensive test suite
            application_components['tests'] = self._generate_test_suite(requirements, application_components)
            
            # Generate documentation
            application_components['documentation'] = self._generate_documentation(requirements, application_components)
            
            # Generate deployment configurations
            application_components['deployment'] = self._generate_deployment_configs(requirements, application_components)
            
            # Validate application architecture
            validation_results = self._validate_application_architecture(application_components)
            
            return {
                'success': True,
                'components': application_components,
                'validation': validation_results,
                'metadata': {
                    'generation_time': datetime.now().isoformat(),
                    'requirements': requirements,
                    'total_files': self._count_generated_files(application_components)
                }
            }
            
        except Exception as e:
            logger.error(f"Full application generation failed: {str(e)}")
            return {
                'success': False,
                'error': str(e),
                'components': {},
                'validation': {'errors': [str(e)]}
            }
    
    def optimize_existing_codebase(self, codebase_path: str, optimization_goals: List[str]) -> Dict[str, Any]:
        """
        Analyze and optimize an entire existing codebase.
        
        Args:
            codebase_path: Path to the codebase to optimize
            optimization_goals: List of optimization objectives
            
        Returns:
            Dictionary containing optimization results and recommendations
        """
        try:
            logger.info(f"Optimizing codebase at: {codebase_path}")
            
            # Analyze existing codebase
            codebase_analysis = self._analyze_codebase_comprehensive(codebase_path)
            
            # Identify optimization opportunities
            optimization_opportunities = self._identify_optimization_opportunities(
                codebase_analysis, optimization_goals
            )
            
            # Generate optimized versions of critical components
            optimizations = {}
            for opportunity in optimization_opportunities:
                optimized_code = self._generate_optimized_code(opportunity)
                optimizations[opportunity['file_path']] = optimized_code
            
            # Validate optimizations don't break functionality
            validation_results = self._validate_optimizations(optimizations, codebase_path)
            
            # Calculate expected performance improvements
            performance_projections = self._calculate_performance_projections(optimizations)
            
            return {
                'success': True,
                'analysis': codebase_analysis,
                'opportunities': optimization_opportunities,
                'optimizations': optimizations,
                'validation': validation_results,
                'performance_projections': performance_projections,
                'recommendations': self._generate_optimization_recommendations(codebase_analysis)
            }
            
        except Exception as e:
            logger.error(f"Codebase optimization failed: {str(e)}")
            return {
                'success': False,
                'error': str(e),
                'analysis': {},
                'optimizations': {}
            }
    
    def _determine_code_type_advanced(self, objective: str, context: Dict[str, Any]) -> str:
        """Advanced code type determination using semantic analysis."""
        # Use LLM to classify the objective more accurately
        classification_prompt = f"""
        Analyze the following objective and determine the most appropriate code type:
        
        Objective: {objective}
        Context: {json.dumps(context or {}, indent=2)}
        
        Choose from: skill, api_endpoint, utility_function, test_case, class, module, application, optimization
        
        Respond with only the code type.
        """
        
        response = self.client.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "You are an expert software architect. Classify code generation objectives accurately."},
                {"role": "user", "content": classification_prompt}
            ],
            temperature=0.1,
            max_tokens=50
        )
        
        return response.choices[0].message.content.strip().lower()
    
    def _prepare_enhanced_context(self, objective: str, code_type: str, 
                                 context: Dict[str, Any], strategy: str) -> Dict[str, Any]:
        """Prepare enhanced context with semantic understanding and learning data."""
        enhanced_context = {
            'objective': objective,
            'code_type': code_type,
            'strategy': strategy,
            'generation_params': self.generation_strategies[strategy],
            'timestamp': datetime.now().isoformat()
        }
        
        if context:
            enhanced_context.update(context)
        
        # Add relevant patterns from knowledge repository
        if self.knowledge_repository:
            relevant_patterns = self.knowledge_repository.get_relevant_patterns(objective, limit=10)
            enhanced_context['patterns'] = relevant_patterns
        
        # Add quality patterns learned from previous generations
        quality_patterns = self._get_relevant_quality_patterns(objective, code_type)
        enhanced_context['quality_patterns'] = quality_patterns
        
        # Add performance baselines
        performance_baseline = self._get_performance_baseline(code_type)
        enhanced_context['performance_baseline'] = performance_baseline
        
        # Add architectural guidelines
        architectural_guidelines = self._get_architectural_guidelines(code_type, objective)
        enhanced_context['architectural_guidelines'] = architectural_guidelines
        
        return enhanced_context
    
    def _generate_multiple_candidates(self, context: Dict[str, Any]) -> List[str]:
        """Generate multiple code candidates using different approaches."""
        candidates = []
        
        # Generate with different temperature settings
        for temp_variant in ['conservative', 'balanced', 'creative']:
            if temp_variant != context['strategy']:
                variant_context = context.copy()
                variant_context['generation_params'] = self.generation_strategies[temp_variant]
                candidate = self._generate_single_candidate(variant_context)
                candidates.append(candidate)
        
        # Generate with current strategy
        main_candidate = self._generate_single_candidate(context)
        candidates.append(main_candidate)
        
        # Generate with architectural patterns
        if context.get('patterns'):
            pattern_candidate = self._generate_with_patterns(context)
            candidates.append(pattern_candidate)
        
        return candidates
    
    def _generate_single_candidate(self, context: Dict[str, Any]) -> str:
        """Generate a single code candidate."""
        prompt = self._build_advanced_generation_prompt(context)
        
        response = self.client.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": self._get_system_prompt(context['code_type'])},
                {"role": "user", "content": prompt}
            ],
            temperature=context['generation_params']['temperature'],
            top_p=context['generation_params']['top_p'],
            max_tokens=3000
        )
        
        return self._extract_code_from_response(response.choices[0].message.content)
    
    def _select_best_candidate(self, candidates: List[str], objective: str, context: Dict[str, Any]) -> str:
        """Select the best candidate based on quality metrics."""
        best_candidate = candidates[0]
        best_score = 0.0
        
        for candidate in candidates:
            if not candidate.strip():
                continue
                
            try:
                # Quick quality assessment
                quality_score = self._quick_quality_assessment(candidate, objective)
                
                if quality_score > best_score:
                    best_score = quality_score
                    best_candidate = candidate
                    
            except Exception as e:
                logger.warning(f"Failed to assess candidate quality: {str(e)}")
                continue
        
        return best_candidate
    
    def _assess_code_quality_comprehensive(self, code: str, objective: str) -> Dict[str, Any]:
        """Comprehensive code quality assessment."""
        assessment = {
            'overall_score': 0.0,
            'syntax': {'valid': False, 'errors': []},
            'performance': {'score': 0.0, 'metrics': {}},
            'readability': {'score': 0.0, 'issues': []},
            'maintainability': {'score': 0.0, 'metrics': {}},
            'security': {'score': 0.0, 'vulnerabilities': []},
            'validation': {'passed': False, 'results': {}}
        }
        
        try:
            # Syntax validation
            assessment['syntax'] = self._validate_syntax(code)
            
            # Performance assessment
            assessment['performance'] = self._assess_performance(code)
            
            # Readability assessment
            assessment['readability'] = self._assess_readability(code)
            
            # Maintainability assessment
            assessment['maintainability'] = self._assess_maintainability(code)
            
            # Security assessment
            assessment['security'] = self._assess_security(code)
            
            # Calculate overall score
            assessment['overall_score'] = self._calculate_overall_quality_score(assessment)
            
        except Exception as e:
            logger.error(f"Quality assessment failed: {str(e)}")
            assessment['validation']['results']['error'] = str(e)
        
        return assessment
    
    def _generate_backend_application(self, requirements: Dict[str, Any]) -> Dict[str, Any]:
        """Generate complete backend application components."""
        backend_components = {}
        
        # Generate main application file
        backend_components['main.py'] = self._generate_flask_main(requirements)
        
        # Generate models
        if requirements.get('models'):
            backend_components['models'] = {}
            for model_name, model_spec in requirements['models'].items():
                backend_components['models'][f"{model_name}.py"] = self._generate_model(model_name, model_spec)
        
        # Generate routes/controllers
        if requirements.get('endpoints'):
            backend_components['routes'] = {}
            for endpoint_group, endpoints in requirements['endpoints'].items():
                backend_components['routes'][f"{endpoint_group}.py"] = self._generate_routes(endpoint_group, endpoints)
        
        # Generate services/business logic
        if requirements.get('services'):
            backend_components['services'] = {}
            for service_name, service_spec in requirements['services'].items():
                backend_components['services'][f"{service_name}.py"] = self._generate_service(service_name, service_spec)
        
        # Generate utilities
        backend_components['utils'] = self._generate_backend_utils(requirements)
        
        # Generate configuration
        backend_components['config.py'] = self._generate_config(requirements)
        
        # Generate requirements.txt
        backend_components['requirements.txt'] = self._generate_requirements(requirements)
        
        return backend_components
    
    def _generate_frontend_application(self, requirements: Dict[str, Any]) -> Dict[str, Any]:
        """Generate complete frontend application components."""
        frontend_components = {}
        
        if requirements.get('frontend_framework') == 'react':
            # Generate React components
            frontend_components = self._generate_react_application(requirements)
        elif requirements.get('frontend_framework') == 'vue':
            # Generate Vue components
            frontend_components = self._generate_vue_application(requirements)
        else:
            # Generate vanilla HTML/CSS/JS
            frontend_components = self._generate_vanilla_frontend(requirements)
        
        return frontend_components
    
    def _calculate_overall_quality_score(self, assessment: Dict[str, Any]) -> float:
        """Calculate weighted overall quality score."""
        score = 0.0
        
        if assessment['syntax']['valid']:
            score += self.quality_weights['syntax_correctness']
        
        score += assessment['performance']['score'] * self.quality_weights['performance']
        score += assessment['readability']['score'] * self.quality_weights['readability']
        score += assessment['maintainability']['score'] * self.quality_weights['maintainability']
        score += assessment['security']['score'] * self.quality_weights['security']
        
        return min(score, 1.0)  # Cap at 1.0
    
    def _record_generation_for_learning(self, objective: str, result: CodeGenerationResult, strategy: str):
        """Record generation results for future learning."""
        code_hash = hashlib.md5(result.code.encode()).hexdigest()
        
        learning_record = {
            'code_hash': code_hash,
            'objective': objective,
            'strategy': strategy,
            'quality_score': result.quality_score,
            'performance_metrics': result.performance_metrics,
            'timestamp': result.timestamp
        }
        
        self.generation_history.append(learning_record)
        
        # Store in knowledge repository if available
        if self.knowledge_repository:
            self.knowledge_repository.add_code_snippet({
                'name': f"Generated_{code_hash[:8]}",
                'code': result.code,
                'objective': objective,
                'quality_score': result.quality_score,
                'metadata': learning_record
            })
    
    def get_generation_statistics(self) -> Dict[str, Any]:
        """Get comprehensive statistics about code generation performance."""
        if not self.generation_history:
            return {'message': 'No generation history available'}
        
        total_generations = len(self.generation_history)
        avg_quality = sum(record['quality_score'] for record in self.generation_history) / total_generations
        
        strategy_performance = defaultdict(list)
        for record in self.generation_history:
            strategy_performance[record['strategy']].append(record['quality_score'])
        
        strategy_stats = {}
        for strategy, scores in strategy_performance.items():
            strategy_stats[strategy] = {
                'count': len(scores),
                'avg_quality': sum(scores) / len(scores),
                'max_quality': max(scores),
                'min_quality': min(scores)
            }
        
        return {
            'total_generations': total_generations,
            'average_quality': avg_quality,
            'strategy_performance': strategy_stats,
            'learning_data_points': sum(len(feedback_list) for feedback_list in self.learning_data.values())
        }
    
    # Additional helper methods would be implemented here...
    # (Due to length constraints, showing the main structure and key methods)

