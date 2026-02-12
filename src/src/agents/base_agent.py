"""Base agent class for all specialized agents."""

from typing import List, Callable, Optional
from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import AzureOpenAIChatCompletionClient

from src.utils.logger import get_logger


logger = get_logger(__name__)


class BaseAgent:
    """Base class for all specialized agents in the system."""
    
    def __init__(
        self,
        name: str,
        system_message: str,
        tools: List[Callable],
        model_client: AzureOpenAIChatCompletionClient,
        description: Optional[str] = None
    ):
        """
        Initialize the base agent.
        
        Args:
            name: Agent name (should be unique)
            system_message: System message defining agent's role and behavior
            tools: List of tool functions the agent can use
            model_client: Azure OpenAI client for LLM interactions
            description: Optional description of agent's capabilities
        """
        self.name = name
        self.system_message = system_message
        self.tools = tools
        self.model_client = model_client
        self.description = description or f"Agent: {name}"
        
        # Create the Autogen AssistantAgent
        self.agent = AssistantAgent(
            name=name,
            model_client=model_client,
            system_message=system_message,
            tools=tools
        )
        
        logger.info(f"Initialized agent: {name} with {len(tools)} tools")
    
    def get_agent(self) -> AssistantAgent:
        """
        Get the underlying Autogen AssistantAgent.
        
        Returns:
            AssistantAgent instance
        """
        return self.agent
    
    def get_capabilities(self) -> dict:
        """
        Get information about the agent's capabilities.
        
        Returns:
            Dictionary containing agent metadata
        """
        return {
            "name": self.name,
            "description": self.description,
            "tools": [tool.__name__ for tool in self.tools],
            "tool_count": len(self.tools)
        }
    
    def __str__(self) -> str:
        """String representation of the agent."""
        return f"{self.name} ({len(self.tools)} tools)"
    
    def __repr__(self) -> str:
        """Detailed representation of the agent."""
        return f"BaseAgent(name='{self.name}', tools={len(self.tools)})"
