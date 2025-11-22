import time
import random
from typing import Dict, Any, List

class PerformanceAnalyzer:
    """
    Monitors system performance and suggests optimization strategies.
    Enhanced with predictive capabilities to identify future bottlenecks.
    """
    def __init__(self):
        # Placeholder for historical performance data (e.g., from Prometheus metrics)
        # In a real system, this would connect to a time-series database.
        self.historical_data: List[Dict[str, Any]] = []
        self.optimization_threshold = 0.85 # If performance score drops below this, suggest optimization

    def record_performance(self, module_name: str, latency_ms: float, cpu_usage: float, memory_usage: float):
        """Records a snapshot of performance data."""
        data = {
            "timestamp": time.time(),
            "module": module_name,
            "latency_ms": latency_ms,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "performance_score": self._calculate_score(latency_ms, cpu_usage, memory_usage)
        }
        self.historical_data.append(data)
        # Keep only the last 100 records for simplicity
        self.historical_data = self.historical_data[-100:]

    def _calculate_score(self, latency_ms: float, cpu_usage: float, memory_usage: float) -> float:
        """Calculates a composite performance score (1.0 is best)."""
        # Simple inverse weighting: lower latency/usage is better
        # Normalization would be required in a real-world scenario
        
        # Example normalization factors (lower is better)
        MAX_LATENCY = 500.0 # ms
        MAX_CPU = 80.0 # percent
        MAX_MEMORY = 500.0 # MB
        
        latency_factor = max(0, 1 - (latency_ms / MAX_LATENCY))
        cpu_factor = max(0, 1 - (cpu_usage / MAX_CPU))
        memory_factor = max(0, 1 - (memory_usage / MAX_MEMORY))
        
        # Weighted average (example weights)
        score = (latency_factor * 0.5) + (cpu_factor * 0.3) + (memory_factor * 0.2)
        return round(score, 3)

    def analyze_current_performance(self) -> Dict[str, Any]:
        """Analyzes the latest performance data."""
        if not self.historical_data:
            return {"status": "No data recorded."}

        latest_data = self.historical_data[-1]
        
        analysis = {
            "status": "OK",
            "latest_score": latest_data["performance_score"],
            "suggestion": "None"
        }

        if latest_data["performance_score"] < self.optimization_threshold:
            analysis["status"] = "Warning"
            analysis["suggestion"] = f"Performance score for {latest_data['module']} is low ({latest_data['performance_score']}). Consider immediate optimization."
        
        return analysis

    def predict_bottlenecks(self) -> Dict[str, Any]:
        """
        Predicts future performance bottlenecks based on historical trends.
        (Placeholder for a real ML model or advanced statistical analysis).
        """
        if len(self.historical_data) < 10:
            return {"status": "Insufficient data for prediction."}

        # --- Predictive Logic Placeholder ---
        # In a real system, this would involve:
        # 1. Feature Engineering (e.g., rolling averages, time-of-day)
        # 2. Training a simple regression or time-series model (e.g., ARIMA, Prophet)
        # 3. Forecasting the performance score for the next time window
        
        # Simple simulation: Check if the average score trend is decreasing
        scores = [d["performance_score"] for d in self.historical_data]
        avg_score = sum(scores) / len(scores)
        
        # Check if the last 10 scores are significantly lower than the overall average
        recent_scores = scores[-10:]
        recent_avg = sum(recent_scores) / len(recent_scores)
        
        prediction = {
            "status": "Stable",
            "prediction_confidence": 0.9,
            "predicted_issue": "None"
        }

        if recent_avg < avg_score * 0.95:
            prediction["status"] = "Potential Bottleneck"
            prediction["prediction_confidence"] = round(random.uniform(0.7, 0.9), 2)
            prediction["predicted_issue"] = "Performance is trending downward. Likely due to increased load or memory leak in a core module."
            
        return prediction

# Example Usage
if __name__ == "__main__":
    pa = PerformanceAnalyzer()

    # Simulate recording data
    print("--- Recording Initial Performance Data ---")
    for i in range(15):
        latency = 100 + random.randint(0, 50)
        cpu = 20 + random.randint(0, 10)
        memory = 100 + random.randint(0, 20)
        pa.record_performance("CGE", latency, cpu, memory)
        time.sleep(0.1)

    print("\n--- Current Analysis ---")
    print(pa.analyze_current_performance())

    print("\n--- Predictive Analysis (Stable) ---")
    print(pa.predict_bottlenecks())

    # Simulate a performance drop
    print("\n--- Simulating Performance Drop ---")
    for i in range(10):
        latency = 300 + random.randint(0, 100) # High latency
        cpu = 60 + random.randint(0, 15) # High CPU
        memory = 400 + random.randint(0, 50) # High Memory
        pa.record_performance("CGE", latency, cpu, memory)
        time.sleep(0.1)

    print("\n--- Current Analysis (Warning) ---")
    print(pa.analyze_current_performance())

    print("\n--- Predictive Analysis (Bottleneck) ---")
    print(pa.predict_bottlenecks())
