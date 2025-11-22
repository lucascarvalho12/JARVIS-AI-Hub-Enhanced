import os
import time
from typing import Dict, Any, Optional

# Constants for cost and token limits (example values)
# These should be configurable via environment variables or a dedicated config file
COST_PER_TOKEN_GPT4 = 0.00003  # Example: $30 / 1M tokens
COST_PER_TOKEN_GPT35 = 0.0000015 # Example: $1.50 / 1M tokens
DAILY_COST_LIMIT = 5.00 # $5.00 daily limit for self-development
DAILY_TOKEN_LIMIT = 5_000_000 # 5 million tokens daily limit

class ResourceManager:
    """
    Manages resource consumption (tokens, cost, time) for self-development tasks.
    Implements cost optimization logic by selecting the most appropriate LLM model.
    """
    def __init__(self, daily_cost_limit: float = DAILY_COST_LIMIT, daily_token_limit: int = DAILY_TOKEN_LIMIT):
        self.daily_cost_limit = daily_cost_limit
        self.daily_token_limit = daily_token_limit
        self.current_daily_cost = 0.0
        self.current_daily_tokens = 0
        self.model_costs = {
            "gpt-4": COST_PER_TOKEN_GPT4,
            "gpt-3.5-turbo": COST_PER_TOKEN_GPT35,
            # Add other models here
        }
        self.reset_time = time.time() + 86400 # Reset after 24 hours

    def _check_and_reset_daily_limits(self):
        """Resets daily limits if a new day has started."""
        if time.time() >= self.reset_time:
            self.current_daily_cost = 0.0
            self.current_daily_tokens = 0
            self.reset_time = time.time() + 86400

    def get_optimal_model(self, task_complexity: str) -> str:
        """
        Selects the most cost-effective model based on task complexity and current budget.

        :param task_complexity: 'low', 'medium', or 'high'
        :return: Recommended model name
        """
        self._check_and_reset_daily_limits()

        # Check if budget is critically low
        if self.current_daily_cost > self.daily_cost_limit * 0.9:
            print("Warning: Daily cost limit approaching. Switching to lowest-cost model.")
            return "gpt-3.5-turbo" # Fallback to cheapest

        if task_complexity == 'high':
            # High complexity tasks (e.g., code generation, complex refactoring) require powerful models
            return "gpt-4"
        elif task_complexity == 'medium':
            # Medium complexity (e.g., code analysis, research synthesis) can use a balanced model
            return "gpt-3.5-turbo" # Or a slightly cheaper GPT-4 variant if available
        elif task_complexity == 'low':
            # Low complexity (e.g., simple data retrieval, logging, minor text generation)
            return "gpt-3.5-turbo"
        else:
            return "gpt-3.5-turbo"

    def record_usage(self, model_name: str, tokens_used: int):
        """
        Records the tokens and estimated cost for a completed task.

        :param model_name: The name of the model used.
        :param tokens_used: The number of tokens consumed.
        """
        self._check_and_reset_daily_limits()

        cost_per_token = self.model_costs.get(model_name, 0)
        estimated_cost = tokens_used * cost_per_token

        self.current_daily_cost += estimated_cost
        self.current_daily_tokens += tokens_used

        print(f"Usage recorded: Model={model_name}, Tokens={tokens_used}, Cost=${estimated_cost:.4f}")

    def check_budget_status(self) -> Dict[str, Any]:
        """Returns the current budget status."""
        self._check_and_reset_daily_limits()
        cost_remaining = max(0, self.daily_cost_limit - self.current_daily_cost)
        tokens_remaining = max(0, self.daily_token_limit - self.current_daily_tokens)

        return {
            "daily_cost_limit": self.daily_cost_limit,
            "current_daily_cost": self.current_daily_cost,
            "cost_remaining": cost_remaining,
            "cost_exceeded": self.current_daily_cost > self.daily_cost_limit,
            "daily_token_limit": self.daily_token_limit,
            "current_daily_tokens": self.current_daily_tokens,
            "tokens_remaining": tokens_remaining,
            "tokens_exceeded": self.current_daily_tokens > self.daily_token_limit,
        }

# Example Usage (for testing and demonstration)
if __name__ == "__main__":
    manager = ResourceManager(daily_cost_limit=0.10, daily_token_limit=10000) # Set a low limit for testing

    # 1. Check initial status
    print("--- Initial Status ---")
    print(manager.check_budget_status())

    # 2. High complexity task (should use gpt-4)
    model_high = manager.get_optimal_model('high')
    print(f"\nOptimal model for HIGH complexity: {model_high}")
    manager.record_usage(model_high, 1000)

    # 3. Low complexity task (should use gpt-3.5-turbo)
    model_low = manager.get_optimal_model('low')
    print(f"Optimal model for LOW complexity: {model_low}")
    manager.record_usage(model_low, 500)

    # 4. Check status after usage
    print("\n--- Status After Usage ---")
    print(manager.check_budget_status())

    # 5. Simulate exceeding the budget
    print("\n--- Simulating Budget Exceeded ---")
    # Use a large number of tokens to exceed the cost limit
    manager.record_usage("gpt-4", 3000) 
    
    # 6. Check status after exceeding
    status = manager.check_budget_status()
    print(status)

    # 7. Check optimal model when budget is exceeded (should force cheapest)
    model_exceeded = manager.get_optimal_model('high')
    print(f"\nOptimal model for HIGH complexity (budget exceeded): {model_exceeded}")
    assert model_exceeded == "gpt-3.5-turbo"
