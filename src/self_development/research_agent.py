"""
Advanced Research Agent (ARA) for JARVIS AI Hub Self-Development Module

This module provides enhanced research capabilities, enabling JARVIS to proactively
gather information, synthesize findings, assess credibility, and support goal-oriented
self-development and problem-solving.
"""

import os
import json
import logging
from typing import Dict, List, Any, Optional
from datetime import datetime
from openai import OpenAI
from bs4 import BeautifulSoup
import requests
from urllib.parse import urljoin

logger = logging.getLogger(__name__)

class AdvancedResearchAgent:
    """
    The ARA conducts proactive, goal-oriented research, synthesizes information,
    and assesses credibility to support JARVIS's self-development and task execution.
    """

    def __init__(self, knowledge_repository=None):
        self.client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
        self.knowledge_repository = knowledge_repository
        self.search_engine_api_key = os.getenv("GOOGLE_SEARCH_API_KEY") # Assuming Google Custom Search API
        self.search_engine_cx = os.getenv("GOOGLE_SEARCH_CX")
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }
        logger.info("Advanced Research Agent initialized")

    def conduct_research(self, topic: str, objective: str, depth: int = 2) -> Dict[str, Any]:
        """
        Conducts comprehensive, goal-oriented research on a given topic.

        Args:
            topic: The main subject of the research.
            objective: The specific goal or question the research aims to answer.
            depth: How many layers of search to perform (e.g., initial search, then follow-up on promising links).

        Returns:
            A dictionary containing synthesized findings, relevant sources, and a confidence score.
        """
        logger.info(f"Initiating research on topic: [1m{topic}[0m with objective: [1m{objective}[0m")
        all_findings = []
        all_sources = []
        search_queries = self._generate_initial_queries(topic, objective)

        for i in range(depth):
            logger.debug(f"Research depth {i+1}/{depth}. Queries: {search_queries}")
            new_results = self._perform_web_search(search_queries)
            all_findings.extend(new_results["findings"])
            all_sources.extend(new_results["sources"])

            if not new_results["sources"]:
                logger.warning(f"No new sources found at depth {i+1}. Stopping further exploration.")
                break

            # Generate follow-up queries based on current findings and objective
            search_queries = self._generate_follow_up_queries(all_findings, objective, i)
            if not search_queries:
                logger.debug("No more follow-up queries generated. Stopping research.")
                break

        synthesized_report = self._synthesize_findings(all_findings, objective)
        credibility_score = self._assess_overall_credibility(all_sources)

        research_result = {
            "topic": topic,
            "objective": objective,
            "report": synthesized_report,
            "sources": all_sources,
            "confidence_score": credibility_score,
            "timestamp": datetime.now().isoformat()
        }

        if self.knowledge_repository:
            self.knowledge_repository.add_research_finding(research_result)

        logger.info(f"Research completed for [1m{topic}[0m. Confidence: {credibility_score:.2f}")
        return research_result

    def _generate_initial_queries(self, topic: str, objective: str) -> List[str]:
        """
        Generates initial search queries based on the topic and objective.
        """
        prompt = f"""
        Generate 3-5 concise and effective web search queries to research the following topic with the given objective.
        Focus on broad terms first, then slightly more specific ones.

        Topic: {topic}
        Objective: {objective}

        Return queries as a JSON list of strings.
        Example: ["query1", "query2", "query3"]
        """
        response = self.client.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "You are an expert research strategist."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.2,
            max_tokens=200
        )
        try:
            queries = json.loads(response.choices[0].message.content)
            return queries
        except json.JSONDecodeError:
            logger.error("Failed to decode JSON from LLM response for initial queries.")
            return [f"{topic} {objective}"]

    def _perform_web_search(self, queries: List[str]) -> Dict[str, List]:
        """
        Performs web search using the provided queries and extracts content.
        """
        findings = []
        sources = []
        for query in queries:
            try:
                # Replace with actual search API call
                # For demonstration, using a placeholder
                search_results = self._mock_search_api(query)
                for item in search_results.get("items", []):
                    url = item.get("link")
                    if url and url not in [s["url"] for s in sources]:
                        content = self._scrape_content(url)
                        if content:
                            findings.append({"query": query, "url": url, "content": content})
                            sources.append({"url": url, "title": item.get("title"), "snippet": item.get("snippet")})
            except Exception as e:
                logger.error(f"Error during web search for query [1m{query}[0m: {e}")
        return {"findings": findings, "sources": sources}

    def _scrape_content(self, url: str) -> Optional[str]:
        """
        Scrapes the main textual content from a given URL.
        """
        try:
            response = requests.get(url, headers=self.headers, timeout=10)
            response.raise_for_status()
            soup = BeautifulSoup(response.text, "html.parser")
            # Remove script and style elements
            for script in soup(["script", "style"]):
                script.extract()
            # Get text
            text = soup.get_text()
            # Break into lines and remove leading and trailing space on each
            lines = (line.strip() for line in text.splitlines())
            # Break multi-headlines into a line each
            chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
            # Drop blank lines
            text = "\n".join(chunk for chunk in chunks if chunk)
            return text[:5000]  # Limit content length
        except Exception as e:
            logger.warning(f"Failed to scrape content from {url}: {e}")
            return None

    def _generate_follow_up_queries(self, findings: List[Dict], objective: str, current_depth: int) -> List[str]:
        """
        Generates follow-up queries based on the current findings and objective.
        """
        if not findings:
            return []
        prompt = f"""
        Based on the following research findings and the main objective, generate 2-3 new, more specific search queries to deepen the research.

        Main Objective: {objective}

        Current Findings:
        """
        for finding in findings[-3:]:
            prompt += f"- {finding['content'][:300]}...\n"
        prompt += "\nReturn queries as a JSON list of strings."

        response = self.client.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "You are an expert research analyst."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.5,
            max_tokens=200
        )
        try:
            queries = json.loads(response.choices[0].message.content)
            return queries
        except json.JSONDecodeError:
            logger.error("Failed to decode JSON from LLM response for follow-up queries.")
            return []

    def _synthesize_findings(self, findings: List[Dict], objective: str) -> str:
        """
        Synthesizes the collected findings into a coherent report.
        """
        prompt = f"""
        Synthesize the following research findings into a comprehensive report that addresses the objective: [1m{objective}[0m.

        Findings:
        """
        for finding in findings:
            prompt += f"---\nSource: {finding['url']}\nContent: {finding['content']}\n---\n"
        prompt += "\nSynthesize the information into a detailed, well-structured report."

        response = self.client.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "You are a senior research analyst and writer."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3,
            max_tokens=4000
        )
        return response.choices[0].message.content

    def _assess_overall_credibility(self, sources: List[Dict]) -> float:
        """
        Assesses the overall credibility of the research based on the sources.
        """
        if not sources:
            return 0.0
        # Simple credibility assessment based on domain diversity and number of sources
        domains = {urljoin(s["url"], "/") for s in sources}
        credibility = min(1.0, (len(sources) / 10.0) * 0.7 + (len(domains) / 5.0) * 0.3)
        return credibility

    def _mock_search_api(self, query: str) -> Dict:
        """
        A mock search API for demonstration purposes.
        Replace with a real search API like Google Custom Search.
        """
        return {
            "items": [
                {
                    "title": f"Mock Search Result for [1m{query}[0m",
                    "link": f"https://example.com/search?q={query.replace(' ', '+')}",
                    "snippet": f"This is a mock search result for the query [1m{query}[0m. It contains relevant information."
                }
            ]
        }


