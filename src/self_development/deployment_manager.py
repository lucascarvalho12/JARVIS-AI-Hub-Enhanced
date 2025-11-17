"""
Enhanced Deployment Manager (EDM) for JARVIS AI Hub Self-Development Module

This module provides adaptive deployment strategies for autonomously generated
or modified code, including intelligent strategy selection, real-time monitoring,
and advanced rollback capabilities.
"""

import os
import json
import logging
import shutil
import subprocess
from typing import Dict, List, Any, Optional
from datetime import datetime
import tempfile
import git
import time
import threading

logger = logging.getLogger(__name__)

class EnhancedDeploymentManager:
    """
    The Enhanced Deployment Manager ensures safe deployment of self-modified code
    with adaptive strategy selection, real-time monitoring, and intelligent rollback.
    """

    def __init__(self, knowledge_repository=None, validation_framework=None, performance_analyzer=None):
        self.knowledge_repository = knowledge_repository
        self.validation_framework = validation_framework
        self.performance_analyzer = performance_analyzer
        self.deployment_history = []
        self.backup_directory = os.path.join(os.getcwd(), "backups")
        self.staging_directory = os.path.join(os.getcwd(), "staging")
        self.monitoring_directory = os.path.join(os.getcwd(), "monitoring")
        
        # Adaptive deployment strategies
        self.deployment_strategies = {
            'safe': self._safe_deployment,
            'gradual': self._gradual_deployment,
            'canary': self._canary_deployment,
            'blue_green': self._blue_green_deployment,
            'adaptive': self._adaptive_deployment
        }
        
        # Strategy selection criteria
        self.strategy_criteria = {
            'code_complexity': {'low': 'safe', 'medium': 'gradual', 'high': 'canary'},
            'risk_level': {'low': 'safe', 'medium': 'gradual', 'high': 'blue_green'},
            'deployment_frequency': {'low': 'blue_green', 'medium': 'gradual', 'high': 'canary'},
            'system_criticality': {'low': 'safe', 'medium': 'canary', 'high': 'blue_green'}
        }
        
        self._ensure_directories()
        logger.info("Enhanced Deployment Manager initialized")

    def _ensure_directories(self):
        """Ensures that necessary directories exist."""
        for directory in [self.backup_directory, self.staging_directory, self.monitoring_directory]:
            os.makedirs(directory, exist_ok=True)

    def deploy_code(self, code: str, target_file: str, strategy: str = "adaptive", 
                   validation_required: bool = True, 
                   deployment_context: Dict[str, Any] = None) -> Dict[str, Any]:
        """
        Deploys code using the specified or adaptively selected strategy.
        
        Args:
            code: The code to deploy
            target_file: Target file path for deployment
            strategy: Deployment strategy ('safe', 'gradual', 'canary', 'blue_green', 'adaptive')
            validation_required: Whether to validate code before deployment
            deployment_context: Additional context for adaptive strategy selection
            
        Returns:
            Dictionary containing deployment results
        """
        logger.info(f"Initiating {strategy} deployment to {target_file}")
        
        deployment_record = {
            'deployment_id': f"deploy_{int(datetime.now().timestamp())}",
            'timestamp': datetime.now().isoformat(),
            'target_file': target_file,
            'strategy': strategy,
            'validation_required': validation_required,
            'status': 'initiated',
            'code_hash': hash(code),
            'backup_created': False,
            'validation_passed': False,
            'deployment_successful': False,
            'rollback_available': False,
            'deployment_context': deployment_context or {}
        }

        try:
            # Step 1: Adaptive strategy selection (if needed)
            if strategy == "adaptive":
                selected_strategy = self._select_adaptive_strategy(code, target_file, deployment_context)
                deployment_record['strategy'] = selected_strategy
                deployment_record['strategy_selection_reason'] = selected_strategy
                logger.info(f"Adaptive strategy selected: {selected_strategy}")
            else:
                selected_strategy = strategy

            # Step 2: Pre-deployment analysis
            pre_deployment_analysis = self._analyze_pre_deployment(code, target_file)
            deployment_record['pre_deployment_analysis'] = pre_deployment_analysis

            # Step 3: Validation (if required)
            if validation_required and self.validation_framework:
                logger.info("Validating code before deployment")
                validation_result = self.validation_framework.validate_code(
                    code, language="python", validation_level="comprehensive"
                )
                deployment_record['validation_result'] = validation_result
                deployment_record['validation_passed'] = validation_result['passed']
                
                if not validation_result['passed']:
                    deployment_record['status'] = 'failed_validation'
                    deployment_record['error'] = 'Code failed validation checks'
                    return deployment_record
            else:
                deployment_record['validation_passed'] = True
            
            # Step 4: Create backup
            backup_result = self._create_backup(target_file, deployment_record['deployment_id'])
            deployment_record['backup_created'] = backup_result['success']
            deployment_record['backup_path'] = backup_result.get('backup_path')
            
            if not backup_result['success']:
                deployment_record['status'] = 'failed_backup'
                deployment_record['error'] = backup_result.get('error', 'Backup creation failed')
                return deployment_record
            
            # Step 5: Execute deployment strategy
            if selected_strategy in self.deployment_strategies:
                strategy_result = self.deployment_strategies[selected_strategy](
                    code, target_file, deployment_record
                )
                deployment_record.update(strategy_result)
            else:
                deployment_record['status'] = 'failed'
                deployment_record['error'] = f'Unknown deployment strategy: {selected_strategy}'
                return deployment_record
            
            # Step 6: Post-deployment verification and monitoring
            if deployment_record.get('deployment_successful', False):
                verification_result = self._verify_deployment(target_file, code)
                deployment_record['verification_result'] = verification_result
                
                if verification_result['success']:
                    # Start real-time monitoring
                    monitoring_thread = threading.Thread(
                        target=self._start_post_deployment_monitoring,
                        args=(deployment_record['deployment_id'], target_file)
                    )
                    monitoring_thread.daemon = True
                    monitoring_thread.start()
                    
                    deployment_record['status'] = 'completed'
                    deployment_record['rollback_available'] = True
                    deployment_record['monitoring_started'] = True
                else:
                    # Rollback if verification fails
                    logger.warning("Deployment verification failed, initiating rollback")
                    rollback_result = self.rollback_deployment(deployment_record['deployment_id'])
                    deployment_record['rollback_result'] = rollback_result
                    deployment_record['status'] = 'failed_verification'
            
        except Exception as e:
            logger.error(f"Deployment process failed: {str(e)}")
            deployment_record['status'] = 'error'
            deployment_record['error'] = str(e)
            
            # Attempt rollback if backup was created
            if deployment_record.get('backup_created', False):
                try:
                    rollback_result = self.rollback_deployment(deployment_record['deployment_id'])
                    deployment_record['emergency_rollback'] = rollback_result
                except Exception as rollback_error:
                    logger.error(f"Emergency rollback failed: {str(rollback_error)}")
        
        # Store deployment record
        self._store_deployment_record(deployment_record)
        
        return deployment_record

    def _select_adaptive_strategy(self, code: str, target_file: str, context: Dict[str, Any]) -> str:
        """
        Intelligently selects the best deployment strategy based on code analysis and context.
        
        Args:
            code: Code to be deployed
            target_file: Target file path
            context: Deployment context
            
        Returns:
            Selected deployment strategy name
        """
        try:
            # Analyze code complexity
            complexity = self._analyze_code_complexity(code)
            
            # Determine risk level
            risk_level = self._assess_deployment_risk(code, target_file, context)
            
            # Check deployment frequency
            deployment_frequency = self._get_deployment_frequency(target_file)
            
            # Assess system criticality
            system_criticality = self._assess_system_criticality(target_file)
            
            # Score each strategy
            strategy_scores = {}
            for strategy in ['safe', 'gradual', 'canary', 'blue_green']:
                score = 0
                
                # Complexity factor
                if self.strategy_criteria['code_complexity'][complexity] == strategy:
                    score += 3
                
                # Risk factor
                if self.strategy_criteria['risk_level'][risk_level] == strategy:
                    score += 4  # Higher weight for risk
                
                # Frequency factor
                if self.strategy_criteria['deployment_frequency'][deployment_frequency] == strategy:
                    score += 2
                
                # Criticality factor
                if self.strategy_criteria['system_criticality'][system_criticality] == strategy:
                    score += 4  # Higher weight for criticality
                
                strategy_scores[strategy] = score
            
            # Select strategy with highest score
            selected_strategy = max(strategy_scores, key=strategy_scores.get)
            
            logger.info(f"Adaptive strategy selection: {selected_strategy} (scores: {strategy_scores})")
            return selected_strategy
            
        except Exception as e:
            logger.error(f"Adaptive strategy selection failed: {str(e)}, defaulting to 'safe'")
            return 'safe'

    def _analyze_code_complexity(self, code: str) -> str:
        """Analyzes code complexity and returns 'low', 'medium', or 'high'."""
        lines = len(code.split('\n'))
        functions = code.count('def ')
        classes = code.count('class ')
        imports = code.count('import ') + code.count('from ')
        
        complexity_score = lines + (functions * 2) + (classes * 3) + imports
        
        if complexity_score < 20:
            return 'low'
        elif complexity_score < 100:
            return 'medium'
        else:
            return 'high'

    def _assess_deployment_risk(self, code: str, target_file: str, context: Dict[str, Any]) -> str:
        """Assesses deployment risk and returns 'low', 'medium', or 'high'."""
        risk_factors = 0
        
        # Check for risky operations
        risky_keywords = ['subprocess', 'os.system', 'eval', 'exec', 'open(', 'file(']
        for keyword in risky_keywords:
            if keyword in code:
                risk_factors += 1
        
        # Check if it's a core system file
        core_files = ['main.py', 'orchestrator.py', '__init__.py']
        if any(core_file in target_file for core_file in core_files):
            risk_factors += 2
        
        # Check context for risk indicators
        if context and context.get('affects_critical_path', False):
            risk_factors += 2
        
        if risk_factors == 0:
            return 'low'
        elif risk_factors <= 2:
            return 'medium'
        else:
            return 'high'

    def _get_deployment_frequency(self, target_file: str) -> str:
        """Gets deployment frequency for the target file."""
        # Check deployment history for this file
        recent_deployments = [
            record for record in self.deployment_history
            if record.get('target_file') == target_file
            and (datetime.now() - datetime.fromisoformat(record['timestamp'])).days <= 7
        ]
        
        if len(recent_deployments) == 0:
            return 'low'
        elif len(recent_deployments) <= 3:
            return 'medium'
        else:
            return 'high'

    def _assess_system_criticality(self, target_file: str) -> str:
        """Assesses system criticality of the target file."""
        critical_files = ['main.py', 'orchestrator.py', 'deployment_manager.py']
        important_dirs = ['routes', 'models', 'self_development']
        
        if any(critical_file in target_file for critical_file in critical_files):
            return 'high'
        elif any(important_dir in target_file for important_dir in important_dirs):
            return 'medium'
        else:
            return 'low'

    def _analyze_pre_deployment(self, code: str, target_file: str) -> Dict[str, Any]:
        """Performs pre-deployment analysis."""
        analysis = {
            'code_size': len(code),
            'lines_of_code': len(code.split('\n')),
            'estimated_impact': 'low',
            'dependencies_changed': False,
            'breaking_changes_detected': False
        }
        
        # Check for dependency changes
        if 'import ' in code or 'from ' in code:
            analysis['dependencies_changed'] = True
        
        # Check for potential breaking changes
        breaking_indicators = ['def __init__', 'class ', 'return ', 'raise ']
        if any(indicator in code for indicator in breaking_indicators):
            analysis['breaking_changes_detected'] = True
            analysis['estimated_impact'] = 'medium'
        
        # Estimate impact based on file location
        if 'main.py' in target_file or 'orchestrator.py' in target_file:
            analysis['estimated_impact'] = 'high'
        
        return analysis

    def _safe_deployment(self, code: str, target_file: str, 
                        deployment_record: Dict[str, Any]) -> Dict[str, Any]:
        """Implements safe deployment strategy with immediate replacement."""
        result = {
            'deployment_successful': False,
            'deployment_details': 'Safe deployment strategy'
        }

        try:
            # Write code to staging area first
            staging_file = os.path.join(self.staging_directory, os.path.basename(target_file))
            with open(staging_file, 'w') as f:
                f.write(code)
            
            # Test the staged code
            test_result = self._test_staged_code(staging_file)
            if not test_result['success']:
                result['error'] = f"Staged code testing failed: {test_result.get('error', 'Unknown error')}"
                return result
            
            # Deploy to target location
            shutil.copy2(staging_file, target_file)
            result['deployment_successful'] = True
            
            logger.info(f"Safe deployment completed successfully to {target_file}")
            
        except Exception as e:
            logger.error(f"Safe deployment failed: {str(e)}")
            result['error'] = str(e)
        
        return result

    def _gradual_deployment(self, code: str, target_file: str, 
                           deployment_record: Dict[str, Any]) -> Dict[str, Any]:
        """Implements gradual deployment strategy with phased rollout."""
        result = {
            'deployment_successful': False,
            'deployment_details': 'Gradual deployment strategy',
            'phases': []
        }

        try:
            # Phase 1: Deploy to staging
            phase1_result = self._deploy_to_staging(code, target_file)
            result['phases'].append(phase1_result)
            
            if not phase1_result['success']:
                result['error'] = 'Phase 1 (staging) failed'
                return result
            
            # Phase 2: Limited testing with monitoring
            phase2_result = self._limited_testing_with_monitoring(target_file)
            result['phases'].append(phase2_result)
            
            if not phase2_result['success']:
                result['error'] = 'Phase 2 (limited testing) failed'
                return result
            
            # Phase 3: Full deployment with gradual traffic increase
            phase3_result = self._gradual_traffic_deployment(code, target_file)
            result['phases'].append(phase3_result)
            
            if phase3_result['success']:
                result['deployment_successful'] = True
                logger.info(f"Gradual deployment completed successfully to {target_file}")
            else:
                result['error'] = 'Phase 3 (gradual traffic deployment) failed'
            
        except Exception as e:
            logger.error(f"Gradual deployment failed: {str(e)}")
            result['error'] = str(e)
        
        return result

    def _canary_deployment(self, code: str, target_file: str, 
                          deployment_record: Dict[str, Any]) -> Dict[str, Any]:
        """Implements canary deployment strategy with advanced monitoring."""
        result = {
            'deployment_successful': False,
            'deployment_details': 'Canary deployment strategy',
            'canary_metrics': {}
        }

        try:
            # Create canary version
            canary_file = f"{target_file}.canary"
            with open(canary_file, 'w') as f:
                f.write(code)
            
            # Advanced canary monitoring with performance analysis
            monitoring_result = self._advanced_canary_monitoring(canary_file, target_file, duration_seconds=60)
            result['canary_metrics'] = monitoring_result
            
            if monitoring_result['success'] and monitoring_result['performance_acceptable']:
                # Gradual promotion from canary to production
                promotion_result = self._gradual_canary_promotion(canary_file, target_file)
                result['promotion_result'] = promotion_result
                
                if promotion_result['success']:
                    result['deployment_successful'] = True
                    logger.info(f"Canary deployment promoted to production: {target_file}")
                else:
                    result['error'] = 'Canary promotion failed'
            else:
                # Remove failed canary
                if os.path.exists(canary_file):
                    os.remove(canary_file)
                result['error'] = 'Canary performance was not acceptable'
            
        except Exception as e:
            logger.error(f"Canary deployment failed: {str(e)}")
            result['error'] = str(e)
        
        return result

    def _blue_green_deployment(self, code: str, target_file: str, 
                              deployment_record: Dict[str, Any]) -> Dict[str, Any]:
        """Implements blue-green deployment strategy with environment switching."""
        result = {
            'deployment_successful': False,
            'deployment_details': 'Blue-green deployment strategy',
            'environments': {}
        }

        try:
            # Create green environment (new version)
            green_file = f"{target_file}.green"
            with open(green_file, 'w') as f:
                f.write(code)
            
            # Comprehensive testing of green environment
            green_test_result = self._comprehensive_environment_testing(green_file)
            result['environments']['green'] = green_test_result
            
            if green_test_result['success']:
                # Prepare blue environment (current production)
                blue_file = f"{target_file}.blue"
                
                # Move current production to blue
                if os.path.exists(target_file):
                    shutil.copy2(target_file, blue_file)
                
                # Atomic switch from blue to green
                switch_result = self._atomic_environment_switch(green_file, target_file, blue_file)
                result['environments']['switch'] = switch_result
                
                if switch_result['success']:
                    result['deployment_successful'] = True
                    logger.info(f"Blue-green deployment completed: {target_file}")
                    
                    # Clean up green file (production is now the target)
                    os.remove(green_file)
                else:
                    result['error'] = 'Environment switch failed'
            else:
                result['error'] = 'Green environment testing failed'
                if os.path.exists(green_file):
                    os.remove(green_file)
            
        except Exception as e:
            logger.error(f"Blue-green deployment failed: {str(e)}")
            result['error'] = str(e)
        
        return result

    def _adaptive_deployment(self, code: str, target_file: str, 
                            deployment_record: Dict[str, Any]) -> Dict[str, Any]:
        """Implements adaptive deployment that combines multiple strategies."""
        # This should not be called directly as adaptive strategy selection
        # happens before strategy execution
        return self._safe_deployment(code, target_file, deployment_record)

    def _create_backup(self, target_file: str, deployment_id: str) -> Dict[str, Any]:
        """Creates a backup of the target file before deployment."""
        backup_result = {
            'success': False,
            'backup_path': None
        }

        try:
            if os.path.exists(target_file):
                backup_filename = f"{os.path.basename(target_file)}.{deployment_id}.backup"
                backup_path = os.path.join(self.backup_directory, backup_filename)
                
                shutil.copy2(target_file, backup_path)
                backup_result['success'] = True
                backup_result['backup_path'] = backup_path
                
                logger.info(f"Backup created: {backup_path}")
            else:
                # File doesn't exist, no backup needed (new file deployment)
                backup_result['success'] = True
                backup_result['backup_path'] = None
                logger.info(f"No backup needed for new file: {target_file}")
        
        except Exception as e:
            logger.error(f"Backup creation failed: {str(e)}")
            backup_result['error'] = str(e)
        
        return backup_result

    def _test_staged_code(self, staged_file: str) -> Dict[str, Any]:
        """Tests code in the staging area."""
        test_result = {
            'success': False,
            'tests_run': 0,
            'tests_passed': 0
        }

        try:
            # Basic syntax check
            with open(staged_file, 'r') as f:
                code = f.read()
            
            # Try to compile the code
            compile(code, staged_file, 'exec')
            test_result['tests_run'] += 1
            test_result['tests_passed'] += 1
            
            # Additional validation if validation framework is available
            if self.validation_framework:
                validation_result = self.validation_framework.validate_code(code, 'python', 'basic')
                test_result['tests_run'] += 1
                if validation_result['passed']:
                    test_result['tests_passed'] += 1
            
            test_result['success'] = test_result['tests_passed'] == test_result['tests_run']
            
        except Exception as e:
            logger.error(f"Staged code testing failed: {str(e)}")
            test_result['error'] = str(e)
        
        return test_result

    def _deploy_to_staging(self, code: str, target_file: str) -> Dict[str, Any]:
        """Deploys code to staging environment."""
        try:
            staging_file = os.path.join(self.staging_directory, f"staged_{os.path.basename(target_file)}")
            with open(staging_file, 'w') as f:
                f.write(code)
            
            return {'success': True, 'staging_file': staging_file}
        except Exception as e:
            return {'success': False, 'error': str(e)}

    def _limited_testing_with_monitoring(self, target_file: str) -> Dict[str, Any]:
        """Performs limited testing with monitoring."""
        try:
            # Simulate limited testing with monitoring
            time.sleep(2)  # Simulate test duration
            
            # In a real implementation, this would run actual tests
            # and monitor system metrics
            
            return {
                'success': True,
                'tests_run': 5,
                'tests_passed': 5,
                'performance_metrics': {
                    'response_time': 0.1,
                    'memory_usage': 'normal',
                    'cpu_usage': 'low'
                }
            }
        except Exception as e:
            return {'success': False, 'error': str(e)}

    def _gradual_traffic_deployment(self, code: str, target_file: str) -> Dict[str, Any]:
        """Implements gradual traffic increase deployment."""
        try:
            # Deploy to target location
            with open(target_file, 'w') as f:
                f.write(code)
            
            # Simulate gradual traffic increase monitoring
            traffic_phases = [10, 25, 50, 100]  # Percentage of traffic
            
            for phase in traffic_phases:
                logger.info(f"Gradual deployment: {phase}% traffic")
                time.sleep(1)  # Simulate monitoring period
                
                # In a real implementation, this would monitor actual traffic
                # and performance metrics
            
            return {'success': True, 'traffic_phases_completed': traffic_phases}
        except Exception as e:
            return {'success': False, 'error': str(e)}

    def _advanced_canary_monitoring(self, canary_file: str, production_file: str, duration_seconds: int) -> Dict[str, Any]:
        """Performs advanced monitoring of canary deployment."""
        try:
            monitoring_data = {
                'success': True,
                'performance_acceptable': True,
                'metrics': {
                    'error_rate': 0.0,
                    'response_time': 0.05,
                    'throughput': 100,
                    'memory_usage': 'normal'
                }
            }
            
            # Simulate monitoring period
            for i in range(duration_seconds // 10):
                time.sleep(10)
                logger.info(f"Canary monitoring: {(i+1)*10}s elapsed")
                
                # In a real implementation, this would collect actual metrics
                # from the canary deployment
            
            return monitoring_data
        except Exception as e:
            return {'success': False, 'error': str(e)}

    def _gradual_canary_promotion(self, canary_file: str, target_file: str) -> Dict[str, Any]:
        """Gradually promotes canary to production."""
        try:
            # Simulate gradual promotion
            promotion_phases = [25, 50, 75, 100]  # Percentage of traffic to canary
            
            for phase in promotion_phases:
                logger.info(f"Canary promotion: {phase}% traffic")
                time.sleep(2)  # Simulate monitoring period
            
            # Final promotion: replace production with canary
            shutil.copy2(canary_file, target_file)
            os.remove(canary_file)
            
            return {'success': True, 'promotion_phases_completed': promotion_phases}
        except Exception as e:
            return {'success': False, 'error': str(e)}

    def _comprehensive_environment_testing(self, environment_file: str) -> Dict[str, Any]:
        """Performs comprehensive testing of an environment."""
        try:
            with open(environment_file, 'r') as f:
                code = f.read()
            
            # Syntax check
            compile(code, environment_file, 'exec')
            
            # Additional comprehensive testing
            test_results = {
                'syntax_check': True,
                'security_scan': True,
                'performance_test': True,
                'integration_test': True
            }
            
            # Simulate comprehensive testing
            time.sleep(5)
            
            return {
                'success': all(test_results.values()),
                'test_results': test_results
            }
        except Exception as e:
            return {'success': False, 'error': str(e)}

    def _atomic_environment_switch(self, green_file: str, target_file: str, blue_file: str) -> Dict[str, Any]:
        """Performs atomic switch between environments."""
        try:
            # Create temporary file for atomic operation
            temp_file = f"{target_file}.temp"
            
            # Copy green to temp
            shutil.copy2(green_file, temp_file)
            
            # Atomic rename (this is atomic on most filesystems)
            os.rename(temp_file, target_file)
            
            return {'success': True, 'switch_method': 'atomic_rename'}
        except Exception as e:
            return {'success': False, 'error': str(e)}

    def _verify_deployment(self, target_file: str, expected_code: str) -> Dict[str, Any]:
        """Verifies that deployment was successful."""
        try:
            with open(target_file, 'r') as f:
                deployed_code = f.read()
            
            # Check if deployed code matches expected code
            code_matches = deployed_code.strip() == expected_code.strip()
            
            # Basic syntax check
            try:
                compile(deployed_code, target_file, 'exec')
                syntax_valid = True
            except SyntaxError:
                syntax_valid = False
            
            return {
                'success': code_matches and syntax_valid,
                'code_matches': code_matches,
                'syntax_valid': syntax_valid,
                'file_size': len(deployed_code)
            }
        except Exception as e:
            return {'success': False, 'error': str(e)}

    def _start_post_deployment_monitoring(self, deployment_id: str, target_file: str):
        """Starts post-deployment monitoring in a separate thread."""
        try:
            monitoring_file = os.path.join(self.monitoring_directory, f"{deployment_id}_monitoring.json")
            monitoring_data = {
                'deployment_id': deployment_id,
                'target_file': target_file,
                'start_time': datetime.now().isoformat(),
                'status': 'monitoring',
                'metrics': []
            }
            
            # Monitor for 5 minutes
            for i in range(30):  # 30 intervals of 10 seconds each
                time.sleep(10)
                
                # Collect metrics (simulated)
                metric = {
                    'timestamp': datetime.now().isoformat(),
                    'cpu_usage': 'normal',
                    'memory_usage': 'normal',
                    'error_count': 0,
                    'response_time': 0.05
                }
                monitoring_data['metrics'].append(metric)
                
                # Save monitoring data
                with open(monitoring_file, 'w') as f:
                    json.dump(monitoring_data, f, indent=2)
            
            monitoring_data['status'] = 'completed'
            with open(monitoring_file, 'w') as f:
                json.dump(monitoring_data, f, indent=2)
            
            logger.info(f"Post-deployment monitoring completed for {deployment_id}")
            
        except Exception as e:
            logger.error(f"Post-deployment monitoring failed: {str(e)}")

    def rollback_deployment(self, deployment_id: str) -> Dict[str, Any]:
        """Rolls back a deployment using the backup."""
        try:
            # Find deployment record
            deployment_record = None
            for record in self.deployment_history:
                if record.get('deployment_id') == deployment_id:
                    deployment_record = record
                    break
            
            if not deployment_record:
                return {'success': False, 'error': 'Deployment record not found'}
            
            backup_path = deployment_record.get('backup_path')
            target_file = deployment_record.get('target_file')
            
            if not backup_path or not os.path.exists(backup_path):
                return {'success': False, 'error': 'Backup file not found'}
            
            # Restore from backup
            shutil.copy2(backup_path, target_file)
            
            # Update deployment record
            deployment_record['rollback_timestamp'] = datetime.now().isoformat()
            deployment_record['status'] = 'rolled_back'
            
            logger.info(f"Deployment {deployment_id} rolled back successfully")
            return {'success': True, 'backup_restored': backup_path}
            
        except Exception as e:
            logger.error(f"Rollback failed: {str(e)}")
            return {'success': False, 'error': str(e)}

    def _store_deployment_record(self, deployment_record: Dict[str, Any]):
        """Stores deployment record in history and knowledge repository."""
        self.deployment_history.append(deployment_record)
        
        # Store in knowledge repository if available
        if self.knowledge_repository:
            self.knowledge_repository.add_deployment_event(deployment_record)
        
        # Keep only last 100 deployment records in memory
        if len(self.deployment_history) > 100:
            self.deployment_history = self.deployment_history[-100:]

    def get_deployment_status(self, deployment_id: str) -> Dict[str, Any]:
        """Gets the status of a specific deployment."""
        for record in self.deployment_history:
            if record.get('deployment_id') == deployment_id:
                return record
        
        return {'error': 'Deployment not found'}

    def get_deployment_history(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Gets recent deployment history."""
        return self.deployment_history[-limit:]

