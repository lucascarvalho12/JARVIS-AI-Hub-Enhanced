"""
Knowledge & Learning Repository (KLR) for JARVIS AI Hub Self-Development Module

This module serves as JARVIS's long-term memory for self-development,
storing learned patterns, code snippets, research findings, and performance data.
Refactored to use SQLite for enhanced resource management and reduced disk I/O.
"""

import json
import logging
import sqlite3
from typing import Dict, List, Any, Optional
from datetime import datetime

logger = logging.getLogger(__name__)

class KnowledgeRepository:
    """
    The KLR stores and manages all relevant information required for code generation,
    analysis, and research, enabling continuous learning and improvement.
    """

    def __init__(self, db_path: str = "knowledge_base.db"):
        self.db_path = db_path
        # Connect to SQLite database
        self.conn = sqlite3.connect(self.db_path)
        # Set row_factory to sqlite3.Row to allow fetching results as dictionaries
        self.conn.row_factory = sqlite3.Row
        self._create_tables()
        logger.info(f"Knowledge & Learning Repository initialized from {db_path}")

    def _create_tables(self):
        """Creates all necessary tables in the SQLite database."""
        with self.conn:
            # Table definitions for all knowledge types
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
            self.conn.execute('''
                CREATE TABLE IF NOT EXISTS research_findings (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    summary TEXT NOT NULL,
                    timestamp TEXT NOT NULL
                )
            ''')
            self.conn.execute('''
                CREATE TABLE IF NOT EXISTS performance_data (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    component TEXT NOT NULL,
                    data TEXT NOT NULL,
                    timestamp TEXT NOT NULL
                )
            ''')
            self.conn.execute('''
                CREATE TABLE IF NOT EXISTS error_logs_fixes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    error_type TEXT NOT NULL,
                    log_fix TEXT NOT NULL,
                    timestamp TEXT NOT NULL
                )
            ''')
            self.conn.execute('''
                CREATE TABLE IF NOT EXISTS skill_schemas (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    schema TEXT NOT NULL,
                    timestamp TEXT NOT NULL
                )
            ''')
            self.conn.execute('''
                CREATE TABLE IF NOT EXISTS self_development_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    type TEXT NOT NULL,
                    record TEXT NOT NULL,
                    timestamp TEXT NOT NULL
                )
            ''')

    # --- CRUD Operations ---

    def add_code_snippet(self, snippet: Dict[str, Any]):
        snippet["timestamp"] = datetime.now().isoformat()
        with self.conn:
            self.conn.execute(
                "INSERT INTO code_snippets (name, snippet, timestamp) VALUES (?, ?, ?)",
                (snippet.get("name", "Unnamed"), json.dumps(snippet.get("snippet")), snippet["timestamp"])
            )
        logger.debug(f"Added code snippet: {snippet.get('name', 'Unnamed')}")

    def get_code_snippets(self, query: Optional[str] = None) -> List[Dict[str, Any]]:
        if query:
            cursor = self.conn.execute("SELECT * FROM code_snippets WHERE name LIKE ? OR snippet LIKE ?", (f"%{query}%", f"%{query}%"))
        else:
            cursor = self.conn.execute("SELECT * FROM code_snippets")
        return [dict(row) for row in cursor.fetchall()]

    def add_design_pattern(self, pattern: Dict[str, Any]):
        pattern["timestamp"] = datetime.now().isoformat()
        with self.conn:
            self.conn.execute(
                "INSERT INTO design_patterns (name, pattern, timestamp) VALUES (?, ?, ?)",
                (pattern.get("name", "Unnamed"), json.dumps(pattern.get("pattern")), pattern["timestamp"])
            )
        logger.debug(f"Added design pattern: {pattern.get('name', 'Unnamed')}")

    def get_design_patterns(self, query: Optional[str] = None) -> List[Dict[str, Any]]:
        if query:
            cursor = self.conn.execute("SELECT * FROM design_patterns WHERE name LIKE ? OR pattern LIKE ?", (f"%{query}%", f"%{query}%"))
        else:
            cursor = self.conn.execute("SELECT * FROM design_patterns")
        return [dict(row) for row in cursor.fetchall()]

    def add_research_finding(self, finding: Dict[str, Any]):
        finding["timestamp"] = datetime.now().isoformat()
        with self.conn:
            self.conn.execute(
                "INSERT INTO research_findings (title, summary, timestamp) VALUES (?, ?, ?)",
                (finding.get("title", "Untitled"), finding.get("summary", ""), finding["timestamp"])
            )
        logger.debug(f"Added research finding: {finding.get('title', 'Untitled')}")

    def get_research_findings(self, query: Optional[str] = None) -> List[Dict[str, Any]]:
        if query:
            cursor = self.conn.execute("SELECT * FROM research_findings WHERE title LIKE ? OR summary LIKE ?", (f"%{query}%", f"%{query}%"))
        else:
            cursor = self.conn.execute("SELECT * FROM research_findings")
        return [dict(row) for row in cursor.fetchall()]

    def add_performance_data(self, data: Dict[str, Any]):
        data["timestamp"] = datetime.now().isoformat()
        with self.conn:
            self.conn.execute(
                "INSERT INTO performance_data (component, data, timestamp) VALUES (?, ?, ?)",
                (data.get("component", "Unnamed"), json.dumps(data), data["timestamp"])
            )
        logger.debug(f"Added performance data for: {data.get('component', 'Unnamed')}")

    def get_performance_data(self, query: Optional[str] = None) -> List[Dict[str, Any]]:
        if query:
            cursor = self.conn.execute("SELECT * FROM performance_data WHERE component LIKE ? OR data LIKE ?", (f"%{query}%", f"%{query}%"))
        else:
            cursor = self.conn.execute("SELECT * FROM performance_data")
        return [dict(row) for row in cursor.fetchall()]

    def add_error_log_fix(self, log_fix: Dict[str, Any]):
        log_fix["timestamp"] = datetime.now().isoformat()
        with self.conn:
            self.conn.execute(
                "INSERT INTO error_logs_fixes (error_type, log_fix, timestamp) VALUES (?, ?, ?)",
                (log_fix.get("error_type", "Unnamed"), json.dumps(log_fix), log_fix["timestamp"])
            )
        logger.debug(f"Added error log/fix for: {log_fix.get('error_type', 'Unnamed')}")

    def get_error_log_fixes(self, query: Optional[str] = None) -> List[Dict[str, Any]]:
        if query:
            cursor = self.conn.execute("SELECT * FROM error_logs_fixes WHERE error_type LIKE ? OR log_fix LIKE ?", (f"%{query}%", f"%{query}%"))
        else:
            cursor = self.conn.execute("SELECT * FROM error_logs_fixes")
        return [dict(row) for row in cursor.fetchall()]

    def add_skill_schema(self, schema: Dict[str, Any]):
        schema["timestamp"] = datetime.now().isoformat()
        with self.conn:
            self.conn.execute(
                "INSERT INTO skill_schemas (name, schema, timestamp) VALUES (?, ?, ?)",
                (schema.get("name", "Unnamed"), json.dumps(schema), schema["timestamp"])
            )
        logger.debug(f"Added skill schema: {schema.get('name', 'Unnamed')}")

    def get_skill_schemas(self, query: Optional[str] = None) -> List[Dict[str, Any]]:
        if query:
            cursor = self.conn.execute("SELECT * FROM skill_schemas WHERE name LIKE ? OR schema LIKE ?", (f"%{query}%", f"%{query}%"))
        else:
            cursor = self.conn.execute("SELECT * FROM skill_schemas")
        return [dict(row) for row in cursor.fetchall()]

    def add_self_development_history(self, record: Dict[str, Any]):
        record["timestamp"] = datetime.now().isoformat()
        with self.conn:
            self.conn.execute(
                "INSERT INTO self_development_history (type, record, timestamp) VALUES (?, ?, ?)",
                (record.get("type", "Unnamed"), json.dumps(record), record["timestamp"])
            )
        logger.debug(f"Added self-development history record: {record.get('type', 'Unnamed')}")

    def get_self_development_history(self, query: Optional[str] = None) -> List[Dict[str, Any]]:
        if query:
            cursor = self.conn.execute("SELECT * FROM self_development_history WHERE type LIKE ? OR record LIKE ?", (f"%{query}%", f"%{query}%"))
        else:
            cursor = self.conn.execute("SELECT * FROM self_development_history")
        return [dict(row) for row in cursor.fetchall()]

    def get_relevant_patterns(self, objective: str, limit: int = 5) -> List[Dict[str, Any]]:
        """
        Retrieves patterns (code snippets, design patterns) relevant to a given objective.
        This is a simplified implementation; a real system would use vector embeddings for semantic search.
        """
        relevant = []
        keywords = objective.lower().split()
        
        # Simple keyword matching across all knowledge types
        # Note: This is a simplified search. A full implementation would require more complex SQL queries.
        
        # Search code snippets
        for keyword in keywords:
            cursor = self.conn.execute("SELECT name, snippet FROM code_snippets WHERE name LIKE ? OR snippet LIKE ?", (f"%{keyword}%", f"%{keyword}%"))
            for row in cursor.fetchall():
                relevant.append({"type": "code_snippet", "data": dict(row)})
        
        # Search design patterns
        for keyword in keywords:
            cursor = self.conn.execute("SELECT name, pattern FROM design_patterns WHERE name LIKE ? OR pattern LIKE ?", (f"%{keyword}%", f"%{keyword}%"))
            for row in cursor.fetchall():
                relevant.append({"type": "design_pattern", "data": dict(row)})

        # Deduplicate and limit
        unique_relevant = []
        seen_data = set()
        for item in relevant:
            # Use a simple string representation for deduplication
            data_str = json.dumps(item['data'], sort_keys=True)
            if data_str not in seen_data:
                unique_relevant.append(item)
                seen_data.add(data_str)
            if len(unique_relevant) >= limit:
                break
                
        return unique_relevant[:limit]
