"""
Continuous Feedback Loop (CFL) for JARVIS AI Hub Self-Development Module

This module is responsible for collecting feedback from various self-development
components, analyzing it, and using it to drive continuous improvement in the AI's
code generation, modification, and deployment strategies.
"""

import logging
from typing import Dict, Any, List
from datetime import datetime

logger = logging.getLogger(__name__)

class ContinuousFeedbackLoop:
    """
    Manages the continuous feedback loop, collecting data from various sources
    and providing insights for self-improvement.
    """

    def __init__(self, knowledge_repository=None):
        self.knowledge_repository = knowledge_repository
        self.feedback_history = []
        logger.info("Continuous Feedback Loop initialized")

    def collect_feedback(self, source: str, feedback_data: Dict[str, Any]):
        """
        Collects feedback from a specific source.
        
        Args:
            source: The source of the feedback (e.g., 'validation', 'performance', 'deployment')
            feedback_data: A dictionary containing the feedback data
        """
        feedback_entry = {
            "timestamp": datetime.now().isoformat(),
            "source": source,
            "data": feedback_data
        }
        self.feedback_history.append(feedback_entry)
        logger.info(f"Collected feedback from {source}")
        
        if self.knowledge_repository:
            self.knowledge_repository.add_feedback_event(feedback_entry)

    def analyze_feedback(self) -> Dict[str, Any]:
        """
        Analyzes collected feedback to identify patterns, successes, and areas for improvement.
        
        Returns:
            A dictionary containing analysis results and recommendations.
        """
        logger.info("Analyzing collected feedback...")
        analysis_results = {
            "total_feedback_entries": len(self.feedback_history),
            "summary_by_source": {},
            "recommendations": []
        }

        # Simple aggregation by source
        for entry in self.feedback_history:
            source = entry["source"]
            if source not in analysis_results["summary_by_source"]:
                analysis_results["summary_by_source"][source] = {"count": 0, "success_rate": 0.0, "errors": []}
            
            analysis_results["summary_by_source"][source]["count"] += 1
            
            # Example: Calculate success rate for validation/deployment
            if "passed" in entry["data"]:
                if entry["data"]["passed"]:
                    analysis_results["summary_by_source"][source]["success_rate"] += 1
                else:
                    analysis_results["summary_by_source"][source]["errors"].append(entry["data"].get("issues", entry["data"].get("error")))
            elif "deployment_successful" in entry["data"]:
                if entry["data"]["deployment_successful"]:
                    analysis_results["summary_by_source"][source]["success_rate"] += 1
                else:
                    analysis_results["summary_by_source"][source]["errors"].append(entry["data"].get("error"))

        for source, summary in analysis_results["summary_by_source"].items():
            if summary["count"] > 0:
                summary["success_rate"] = (summary["success_rate"] / summary["count"]) * 100
            
            if summary["success_rate"] < 80 and len(summary["errors"]) > 0:
                analysis_results["recommendations"].append(
                    f"Review {source} processes. Success rate is {summary['success_rate']:.2f}%. Common errors: {', '.join(set(summary['errors'][:3]))}"
                )

        if not analysis_results["recommendations"]:
            analysis_results["recommendations"].append("System performing well. Continue monitoring.")

        logger.info("Feedback analysis complete.")
        return analysis_results

    def get_feedback_history(self, limit: int = 10) -> List[Dict[str, Any]]:
        """
        Retrieves recent feedback history.
        """
        return self.feedback_history[-limit:]

    def provide_actionable_insights(self, analysis_results: Dict[str, Any]) -> List[str]:
        """
        Translates analysis results into actionable insights for other modules.
        
        Args:
            analysis_results: Results from analyze_feedback.
            
        Returns:
            A list of actionable insights.
        """
        insights = []
        for recommendation in analysis_results.get("recommendations", []):
            insights.append(f"ACTION REQUIRED: {recommendation}")
        
        # Example: If code generation success rate is low, suggest prompt refinement
        if analysis_results.get("summary_by_source", {}).get("code_generation", {}).get("success_rate", 100) < 70:
            insights.append("SUGGESTION: Refine LLM prompts for code generation to improve success rate.")
        
        return insights


