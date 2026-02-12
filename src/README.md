# Multi-Agent Task System

A Python-based multi-agent system powered by Microsoft Autogen and Azure OpenAI for automating Azure resource management, file system operations, and build monitoring tasks.

## Overview

This system uses a manager agent to orchestrate specialized dev agents, each responsible for specific tasks:

- **Azure Resource Agent**: Manages Azure VMs, storage accounts, resource groups, and cleanup operations
- **File System Agent**: Handles file search, cleanup, and directory management
- **Build Monitor Agent**: Monitors build agents, pipelines, and reports build health

The system provides two interfaces:
1. **Console Application**: Interactive command-line interface
2. **REST API**: Flask-based API for integration with other systems

## Architecture

```
User Input → Manager Agent → Specialized Dev Agents → Tools → Results
```

The Manager Agent analyzes natural language requests and routes them to the appropriate specialized agents, which use stubbed tools (ready for real implementation) to perform operations.

## Features

- Natural language task processing using Azure OpenAI
- Multiple specialized agents for different domains
- Interactive console interface with rich formatting
- REST API for programmatic access
- Docker support for easy deployment
- Stubbed tools ready for real implementation
- Comprehensive logging and error handling

## Prerequisites

- Python 3.10 or higher
- Azure OpenAI account with API key and deployed GPT-4 model
- (Optional) Azure subscription for actual resource management
- (Optional) Docker for containerized deployment

## Installation

### 1. Clone the Repository

```bash
cd C:\sai\dev\myteam\src
```

### 2. Create Virtual Environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment

Copy the example environment file and fill in your Azure OpenAI credentials:

```bash
copy .env.example .env
```

Edit `.env` with your actual values:

```env
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_API_KEY=your-api-key-here
AZURE_OPENAI_DEPLOYMENT=gpt-4
AZURE_OPENAI_API_VERSION=2024-06-01
```

## Usage

### Console Application

Run the interactive console application:

```bash
python -m src.console.main
```

#### Example Commands:

```
> give me application virtual machines
> cleanup old virtual images
> show build agent status
> search for log files in /data/logs
> list resource groups
```

#### Special Commands:

- `help` - Show help and examples
- `agents` - List available agents
- `exit` or `quit` - Exit the application

### REST API

#### Start the API Server:

```bash
python -m src.api.app
```

The API will be available at `http://localhost:5000`

#### API Endpoints:

**Health Check**
```bash
GET /api/health
```

**Process Task**
```bash
POST /api/task
Content-Type: application/json

{
  "query": "give me application virtual machines",
  "context": {}
}
```

**List Agents**
```bash
GET /api/agents
```

**System Info**
```bash
GET /api/info
```

#### Example API Usage (curl):

```bash
# Health check
curl http://localhost:5000/api/health

# Process task
curl -X POST http://localhost:5000/api/task \
  -H "Content-Type: application/json" \
  -d '{"query": "list all virtual machines"}'

# List agents
curl http://localhost:5000/api/agents
```

#### Example API Usage (Python):

```python
import requests

# Process a task
response = requests.post(
    'http://localhost:5000/api/task',
    json={'query': 'give me application virtual machines'}
)
result = response.json()
print(result['result']['output'])
```

## Docker Deployment

### Build and Run with Docker Compose

```bash
# Build and start the API service
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

### Build Docker Image Manually

```bash
# Build image
docker build -t multiagent-system .

# Run API container
docker run -d -p 5000:5000 --env-file .env multiagent-system

# Run console application
docker run -it --env-file .env multiagent-system python -m src.console.main
```

## Project Structure

```
src/
├── agents/                    # Agent implementations
│   ├── base_agent.py         # Base agent class
│   ├── manager_agent.py      # Manager/orchestrator agent
│   ├── azure_resource_agent.py
│   ├── filesystem_agent.py
│   └── build_monitor_agent.py
├── tools/                     # Tool implementations (stubbed)
│   ├── azure_tools.py        # Azure resource tools
│   ├── filesystem_tools.py   # File system tools
│   └── build_tools.py        # Build monitoring tools
├── api/                       # Flask REST API
│   ├── app.py               # Flask application
│   └── routes.py            # API routes
├── console/                   # Console application
│   └── main.py              # Console app entry point
├── config/                    # Configuration
│   └── settings.py          # Settings management
└── utils/                     # Utilities
    ├── llm_client.py        # Azure OpenAI client
    └── logger.py            # Logging configuration
```

## Extending the System

### Adding New Dev Agents

1. Create a new agent file in `src/agents/`:

```python
from src.agents.base_agent import BaseAgent
from autogen_ext.models.openai import AzureOpenAIChatCompletionClient

class MyCustomAgent(BaseAgent):
    SYSTEM_MESSAGE = """Your agent's role and instructions..."""
    
    def __init__(self, model_client: AzureOpenAIChatCompletionClient):
        tools = [my_tool_1, my_tool_2]
        super().__init__(
            name="my_custom_agent",
            system_message=self.SYSTEM_MESSAGE,
            tools=tools,
            model_client=model_client,
            description="What this agent does"
        )
```

2. Register the agent in `manager_agent.py` initialization
3. Update the Manager's system message to include the new agent

### Adding New Tools

1. Create tool functions in the appropriate tools file:

```python
from typing import Annotated

def my_new_tool(
    param1: Annotated[str, "Description of param1"],
    param2: Annotated[int, "Description of param2"] = 10
) -> dict:
    """
    Tool description that the LLM will use.
    
    Args:
        param1: Parameter description
        param2: Parameter description
    
    Returns:
        Dictionary with results
    """
    # Implementation (stubbed or real)
    return {
        "success": True,
        "data": "result"
    }
```

2. Add the tool to the appropriate agent's tools list
3. The LLM will automatically learn to use it based on the docstring

### Implementing Real Tools

The current tools are stubbed with mock data. To implement real functionality:

1. **Azure Tools**: Use the Azure SDK (already in requirements.txt)
   ```python
   from azure.mgmt.compute import ComputeManagementClient
   from azure.identity import DefaultAzureCredential
   
   # Replace stubbed data with actual Azure SDK calls
   ```

2. **File System Tools**: Use Python's built-in modules
   ```python
   import os
   import glob
   import shutil
   
   # Replace stubbed data with actual file operations
   ```

3. **Build Tools**: Integrate with your build system's API
   ```python
   import requests
   
   # Connect to Azure DevOps, Jenkins, or other build systems
   ```

## Configuration

All configuration is managed through environment variables (`.env` file):

| Variable | Description | Default |
|----------|-------------|---------|
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI endpoint URL | Required |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API key | Required |
| `AZURE_OPENAI_DEPLOYMENT` | Model deployment name | `gpt-4` |
| `AZURE_OPENAI_API_VERSION` | API version | `2024-06-01` |
| `FLASK_HOST` | Flask API host | `0.0.0.0` |
| `FLASK_PORT` | Flask API port | `5000` |
| `FLASK_DEBUG` | Flask debug mode | `False` |
| `LOG_LEVEL` | Logging level | `INFO` |
| `AGENT_TIMEOUT` | Agent timeout (seconds) | `300` |
| `MAX_TURNS` | Max conversation turns | `10` |

## Testing

Run tests with pytest:

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src tests/

# Run specific test file
pytest tests/test_agents.py
```

## Troubleshooting

### Common Issues

**1. Import errors**
```
Solution: Ensure virtual environment is activated and dependencies are installed
pip install -r requirements.txt
```

**2. Azure OpenAI authentication errors**
```
Solution: Verify your .env file has correct credentials:
- AZURE_OPENAI_ENDPOINT should end with a /
- AZURE_OPENAI_API_KEY should be valid
- AZURE_OPENAI_DEPLOYMENT should match your deployed model name
```

**3. Module not found errors**
```
Solution: Run from the project root directory and use -m flag:
python -m src.console.main
python -m src.api.app
```

**4. Port already in use (API)**
```
Solution: Change FLASK_PORT in .env or stop the process using port 5000
```

## Security Considerations

- Never commit `.env` file to version control
- Use Azure Managed Identity in production instead of API keys
- Implement proper authentication for the REST API
- Validate and sanitize all user inputs
- Use HTTPS in production
- Implement rate limiting for the API
- Review and restrict agent permissions for destructive operations

## Future Enhancements

- [ ] Implement real Azure SDK integration
- [ ] Add authentication/authorization to REST API
- [ ] Implement task persistence and history
- [ ] Add streaming responses for long-running tasks
- [ ] Create web UI for the system
- [ ] Add more specialized agents (database, monitoring, etc.)
- [ ] Implement agent-to-agent communication patterns
- [ ] Add metrics and monitoring (Application Insights)
- [ ] Create CI/CD pipelines
- [ ] Add comprehensive test coverage

## Azure Deployment

### Azure Container Apps (Recommended)

1. Build and push Docker image to Azure Container Registry
2. Deploy to Azure Container Apps
3. Configure environment variables in Azure portal
4. Enable Azure AD authentication

### Azure App Service

1. Deploy using ZIP or Docker
2. Configure app settings in Azure portal
3. Enable Azure AD authentication

See the architecture plan for detailed deployment instructions.

## Contributing

To contribute to this project:

1. Create a feature branch
2. Make your changes
3. Add tests for new functionality
4. Run tests and linting
5. Submit a pull request

## License

[Specify your license here]

## Support

For issues and questions:
- Review the troubleshooting section
- Check the logs for detailed error messages
- Consult the architecture plan document

## Version History

- **0.1.0** (2026-02-09): Initial release with stubbed tools and core functionality
