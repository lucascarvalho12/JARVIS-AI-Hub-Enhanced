# JARVIS AI Hub - Enhanced Self-Developing AI Companion

Welcome to your personalized JARVIS AI Hub! This project aims to create a sophisticated AI assistant that integrates with your phone, car, and house, and possesses advanced self-development capabilities. It can autonomously generate, modify, and improve its own code, continuously researching and developing itself to become a truly intelligent companion.

## ✨ **Key Features**

### **Core AI Hub Functionality:**
- **Integrated Network**: Connects your phone, car, and house for a unified AI experience.
- **Flask-based Backend**: Robust REST API for device management, conversation history, and task execution.
- **React Web Dashboard**: Modern, intuitive interface for control, monitoring, and interaction.
- **AI Learning**: Pattern recognition and adaptive responses for personalized interactions.

### **🚀 Enhanced Orchestration & Intelligence:**
- **Dynamic Skill System**: JSON schema-based skill definitions for easy extensibility.
- **Circuit Breaker Pattern**: Resilient system that isolates failing components for improved stability.
- **OpenAI GPT Fallback**: Seamless fallback to advanced LLMs (like GPT-4) for unmatched requests, ensuring comprehensive responses.
- **Prometheus Metrics**: Comprehensive monitoring and performance tracking for all components.
- **Advanced API Endpoints**: Health checks, metrics, and dynamic skill management.

### **🧠 Autonomous Self-Development Capabilities (Senior Dev Team Level):**
- **Code Generation Engine (CGE)**: Autonomously generates new code (skills, APIs, utilities, tests) and modifies existing code based on high-level objectives. Now with enhanced capabilities for optimized and robust code output.
- **Code Analyzer & Evaluation Unit (CAEU)**: Analyzes code for quality, complexity, potential bugs, and areas for improvement. Provides insights for refactoring and optimization.
- **Knowledge & Learning Repository (KLR)**: A centralized store for learned patterns, best practices, code snippets, deployment history, and feedback. Continuously updated by other modules.
- **Performance Analyzer (PA)**: Monitors system performance, identifies bottlenecks, and suggests optimization strategies. Integrates with system metrics for real-time feedback.
- **Research Agent (RA)**: Proactively conducts targeted research on new technologies, algorithms, and best practices to inform self-development goals. Now with more proactive and goal-oriented information gathering.
- **Validation Framework (VF)**: Rigorous and comprehensive testing of autonomously generated or modified code, including unit tests, integration tests, and security checks. Ensures code quality and safety before deployment.
- **Deployment Manager (DM)**: Implements adaptive and safe deployment strategies (safe, gradual, canary, blue-green) with intelligent strategy selection, real-time monitoring, and advanced rollback capabilities.
- **Continuous Feedback Loop (CFL)**: Collects feedback from all self-development stages (validation, performance, deployment), analyzes it, and provides actionable insights to continuously improve the AI's development processes.

## 🎯 **Goal: Universal Problem Solver**

The ultimate goal of this JARVIS AI Hub is to evolve into a universal problem-solver, capable of understanding and executing any task entrusted to it. Through its continuous self-development, research, and learning, it aims to achieve the capabilities of an entire senior software and AI development team, constantly improving its own functions and expanding its knowledge base.

## 🛠️ **Setup and Deployment**

For simplified, step-by-step instructions that are easy to follow, please refer to the `SIMPLE_SETUP_GUIDE.md` file.

For detailed technical setup and deployment, follow the instructions below:

### **Prerequisites:**
- **Python 3.9+**
- **Node.js 18+** and **pnpm** (for frontend)
- **Git**
- **OpenAI API Key**: Set as an environment variable `OPENAI_API_KEY`

### **1. Clone the Repository:**
```bash
git clone https://github.com/lucascarvalho12/JARVIS-AI-Hub.git
cd JARVIS-AI-Hub
```

### **2. Backend Setup (Python Flask):**

1.  **Install Python Dependencies:**
    ```bash
    pip3 install --break-system-packages -r requirements.txt
    ```

2.  **Configure Environment Variables:**
    Copy the example environment file and add your OpenAI API key.
    ```bash
    cp .env.example .env
    # Open .env file and add your OPENAI_API_KEY
    ```

3.  **Start the Backend Server:**
    ```bash
    python3 src/main.py
    ```
    *The backend will run on `http://localhost:5000`.*

### **3. Frontend Setup (React):**

1.  **Navigate to the Frontend Directory:**
    ```bash
    cd ai-hub-dashboard
    ```

2.  **Install Node.js Dependencies:**
    ```bash
    pnpm install
    ```

3.  **Start the Frontend Development Server:**
    ```bash
    pnpm run dev --host
    ```
    *The frontend will run on `http://localhost:5173`.*

### **4. Access Your JARVIS AI Hub:**

Once both the backend and frontend servers are running:

1.  Open your web browser and navigate to `http://localhost:5173`.
2.  You should see the JARVIS AI Hub Dashboard interface.
3.  Interact with the AI assistant via the chat interface and explore the various features.

## 🧪 **Testing the System**

To run the integration tests for the backend:
```bash
python3 test_integration.py
```

## 📈 **New API Endpoints (Self-Development):**

- `POST /api/self-development/initiate` - Start autonomous development with a goal.
- `GET /api/self-development/status/{id}` - Monitor development progress.
- `POST /api/self-development/validate` - Manually validate generated code.
- `POST /api/self-development/deploy` - Manually deploy code changes.
- `GET /api/self-development/history` - View self-development history.

## 🔧 **Configuration**

### **Environment Variables**
Create a `.env` file with the following variables:

```env
# OpenAI Configuration
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_API_BASE=https://api.openai.com/v1

# Flask Configuration
FLASK_ENV=development
FLASK_DEBUG=True

# Database Configuration
DATABASE_URL=sqlite:///jarvis_hub.db

# Security
SECRET_KEY=your_secret_key_here

# Self-Development Settings
ENABLE_SELF_DEVELOPMENT=true
VALIDATION_LEVEL=comprehensive
DEFAULT_DEPLOYMENT_STRATEGY=safe
```

## 🧪 **Testing**

### **Run Integration Tests**
```bash
python3 test_integration.py
```

### **Test Self-Development Features**
```bash
# Test code generation
curl -X POST http://localhost:5000/api/self-development/initiate \
  -H "Content-Type: application/json" \
  -d '{"goal": "Create a simple calculator function", "priority": "low"}'

# Test validation framework
curl -X POST http://localhost:5000/api/self-development/validate \
  -H "Content-Type: application/json" \
  -d '{"code": "def add(a, b): return a + b", "language": "python"}'
```

## 📊 **Monitoring & Metrics**

The system provides comprehensive monitoring through:

- **Prometheus Metrics**: Available at `/api/metrics`
- **Health Checks**: Available at `/api/health`
- **Performance Analytics**: Built-in performance tracking
- **Error Logging**: Comprehensive error tracking and analysis
- **Self-Development History**: Track all autonomous improvements

## 🔒 **Security Features**

- **Code Validation**: Comprehensive safety checks for generated code
- **Sandboxed Execution**: Safe execution environment for testing
- **Access Control**: API authentication and authorization
- **Audit Logging**: Complete audit trail of all activities
- **Rollback Capabilities**: Safe rollback for failed deployments

## 🎨 **Frontend Features**

### **Dashboard Themes**
- Corporate Theme (Default)
- Executive Theme
- Minimal Theme

### **Key Interface Components**
- **AI Chat Interface**: Natural language interaction
- **Device Control Panels**: Real-time device management
- **System Monitoring**: Live metrics and performance data
- **Skills Management**: View and manage AI capabilities
- **Error Analysis**: Comprehensive error tracking
- **Settings Panel**: System configuration and preferences

## 🚀 **Advanced Usage**

### **Creating Custom Skills**

1. **Define Schema** (`src/schemas/my_skill/v1.json`):
```json
{
  "skill_name": "my_skill",
  "version": "1.0",
  "description": "My custom skill",
  "parameters": {
    "input": {"type": "string", "required": true}
  }
}
```

2. **Implement Skill** (`src/skills/my_skill.py`):
```python
def execute_skill(parameters):
    input_data = parameters.get("input", "")
    # Your skill logic here
    return {"success": True, "result": f"Processed: {input_data}"}
```

3. **Reload Skills**:
```bash
curl -X POST http://localhost:5000/api/skills/reload
```

### **Autonomous Improvement Workflow**

1. **Initiate Self-Development**:
```python
development_result = ai_hub.initiate_self_development(
    "Optimize database query performance",
    priority="high"
)
```

2. **Monitor Progress**:
```python
status = ai_hub.get_development_status(development_result["development_id"])
```

3. **Review and Deploy**:
```python
if status["validation_passed"]:
    deployment_result = ai_hub.deploy_improvements(
        development_result["development_id"],
        strategy="gradual"
    )
```

## 🤝 **Contributing**

Contributions are welcome! If you have suggestions for improvements or new features, please open an issue or submit a pull request.

### **Development Setup**
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new features
5. Submit a pull request

## 📝 **License**

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 **Support**

- **Documentation**: [Wiki](https://github.com/lucascarvalho12/JARVIS-AI-Hub/wiki)
- **Issues**: [GitHub Issues](https://github.com/lucascarvalho12/JARVIS-AI-Hub/issues)
- **Discussions**: [GitHub Discussions](https://github.com/lucascarvalho12/JARVIS-AI-Hub/discussions)

## 🎯 **Roadmap**

### **Current Version (v2.0)**
- ✅ Self-development capabilities
- ✅ Advanced validation framework
- ✅ Multiple deployment strategies
- ✅ Comprehensive monitoring
- ✅ Professional web interface

### **Upcoming Features (v2.1)**
- 🔄 Enhanced machine learning integration
- 🔄 Voice command processing
- 🔄 Mobile application
- 🔄 Cloud deployment options
- 🔄 Advanced security features

### **Future Vision (v3.0)**
- 🔮 Fully autonomous AI companion
- 🔮 Cross-platform synchronization
- 🔮 Advanced predictive capabilities
- 🔮 Enterprise-grade scalability
- 🔮 AI-to-AI communication protocols

## 🌟 **Acknowledgments**

- OpenAI for GPT integration
- Flask and React communities
- Contributors and testers
- Open source community

---

**JARVIS AI Hub** - *Your Intelligent, Self-Developing AI Companion* 🤖✨

*"The future of AI assistance is here - autonomous, intelligent, and constantly improving."*

