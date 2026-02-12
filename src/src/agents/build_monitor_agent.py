"""Build agent monitoring and management."""

from autogen_ext.models.openai import AzureOpenAIChatCompletionClient

from src.agents.base_agent import BaseAgent
from src.tools.build_tools import (
    get_build_agent_status,
    get_build_pipeline_status,
    get_recent_build_failures,
    trigger_build,
    cancel_build,
    get_build_logs
)
from src.utils.logger import get_logger


logger = get_logger(__name__)


class BuildMonitorAgent(BaseAgent):
    """Agent specialized in build agent monitoring and pipeline management."""
    
    SYSTEM_MESSAGE = """You are a build agent and pipeline monitoring specialist.

Your responsibilities include:
- Monitoring build agent health and status
- Tracking build pipeline execution
- Analyzing build failures and errors
- Triggering and managing build jobs
- Retrieving build logs for troubleshooting

Use the provided tools to monitor and manage build infrastructure. Always provide clear 
status information including agent health, pipeline status, and job counts.

When reporting on build agents, include key metrics like:
- Online/offline status
- Number of running and queued jobs
- Resource usage (CPU, memory)
- Last heartbeat time

When reporting on build pipelines, include:
- Pipeline status (running, queued, idle)
- Last build result and duration
- Branch and trigger information

For build failures, provide detailed error information and context to help with troubleshooting.

Format your responses in a user-friendly way with clear summaries and actionable insights."""
    
    def __init__(self, model_client: AzureOpenAIChatCompletionClient):
        """
        Initialize the Build Monitor Agent.
        
        Args:
            model_client: Azure OpenAI client for LLM interactions
        """
        tools = [
            get_build_agent_status,
            get_build_pipeline_status,
            get_recent_build_failures,
            trigger_build,
            cancel_build,
            get_build_logs
        ]
        
        super().__init__(
            name="build_monitor_agent",
            system_message=self.SYSTEM_MESSAGE,
            tools=tools,
            model_client=model_client,
            description="Monitors build agents and manages build pipelines"
        )
        
        logger.info("Build Monitor Agent initialized")


def create_build_monitor_agent(model_client: AzureOpenAIChatCompletionClient) -> BuildMonitorAgent:
    """
    Factory function to create a Build Monitor Agent.
    
    Args:
        model_client: Azure OpenAI client
    
    Returns:
        BuildMonitorAgent instance
    """
    return BuildMonitorAgent(model_client)
