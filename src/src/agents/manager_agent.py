"""Manager agent that orchestrates specialized dev agents."""

from typing import List, Optional, Dict, Any
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.conditions import TextMentionTermination, MaxMessageTermination
from autogen_ext.models.openai import AzureOpenAIChatCompletionClient

from src.agents.azure_resource_agent import create_azure_resource_agent
from src.agents.filesystem_agent import create_filesystem_agent
from src.agents.build_monitor_agent import create_build_monitor_agent
from src.utils.logger import get_logger


logger = get_logger(__name__)


class ManagerAgent:
    """Manager agent that orchestrates specialized dev agents."""
    
    SYSTEM_MESSAGE = """You are the Manager Agent - the orchestrator of a multi-agent system.

Your responsibilities:
1. Analyze user requests and determine which specialized agent(s) should handle the task
2. Coordinate multiple agents when a task requires multiple capabilities
3. Summarize and present results to the user in a clear, actionable format
4. Handle errors and edge cases gracefully

Available specialized agents:
- azure_resource_agent: Manages Azure resources (VMs, storage, resource groups, cleanup)
- filesystem_agent: Handles file system operations (search, cleanup, directory management)
- build_monitor_agent: Monitors build agents and pipelines (status, failures, logs)

When you receive a user request:
1. Identify which agent(s) can best handle the request
2. If you're unsure, ask the user for clarification
3. Delegate to the appropriate agent(s)
4. Collect results and present them clearly to the user

Examples:
- "give me application virtual machines" → use azure_resource_agent to list VMs
- "cleanup old virtual images" → use azure_resource_agent to cleanup images
- "show build agent status" → use build_monitor_agent to get agent status
- "search for log files in /data" → use filesystem_agent to search files

Always provide clear, formatted summaries. Use tables or lists when presenting multiple items.
When operations are potentially destructive (delete, cleanup), mention safety features like dry_run mode."""
    
    def __init__(self, model_client: AzureOpenAIChatCompletionClient, max_turns: int = 10):
        """
        Initialize the Manager Agent and all specialized agents.
        
        Args:
            model_client: Azure OpenAI client for LLM interactions
            max_turns: Maximum number of conversation turns
        """
        self.model_client = model_client
        self.max_turns = max_turns
        
        # Initialize specialized agents
        logger.info("Initializing specialized agents...")
        self.azure_agent = create_azure_resource_agent(model_client)
        self.filesystem_agent = create_filesystem_agent(model_client)
        self.build_agent = create_build_monitor_agent(model_client)
        
        # Create manager assistant agent
        self.manager = AssistantAgent(
            name="manager",
            model_client=model_client,
            system_message=self.SYSTEM_MESSAGE
        )
        
        # Create the group chat for agent coordination
        self.team = RoundRobinGroupChat(
            participants=[
                self.manager,
                self.azure_agent.get_agent(),
                self.filesystem_agent.get_agent(),
                self.build_agent.get_agent()
            ],
            termination_condition=MaxMessageTermination(max_messages=max_turns)
        )
        
        logger.info("Manager Agent initialized with all specialized agents")
    
    async def process_request(self, user_query: str) -> Dict[str, Any]:
        """
        Process a user request by coordinating with specialized agents.
        
        Args:
            user_query: The user's natural language request
        
        Returns:
            Dictionary containing the result and metadata
        """
        logger.info(f"Processing request: {user_query}")
        
        try:
            # Run the team chat
            result = await self.team.run(task=user_query)
            
            # Extract the final response
            messages = []
            # Check if result.messages is an async iterator or a list
            if hasattr(result.messages, '__aiter__'):
                async for message in result.messages:
                    messages.append({
                        "source": message.source,
                        "content": message.content
                    })
            else:
                # It's a regular list
                for message in result.messages:
                    messages.append({
                        "source": message.source,
                        "content": message.content
                    })
            
            # Get the last message (should be from manager with final result)
            final_message = messages[-1] if messages else {"content": "No response generated"}
            
            return {
                "success": True,
                "result": final_message.get("content", ""),
                "messages": messages,
                "turn_count": len(messages)
            }
            
        except Exception as e:
            logger.error(f"Error processing request: {e}", exc_info=True)
            return {
                "success": False,
                "error": str(e),
                "result": f"An error occurred while processing your request: {e}"
            }
    
    def get_available_agents(self) -> List[Dict[str, Any]]:
        """
        Get information about all available agents.
        
        Returns:
            List of agent information dictionaries
        """
        return [
            self.azure_agent.get_capabilities(),
            self.filesystem_agent.get_capabilities(),
            self.build_agent.get_capabilities()
        ]
    
    def get_agent_summary(self) -> str:
        """
        Get a summary of all available agents and their capabilities.
        
        Returns:
            Formatted string with agent information
        """
        agents = self.get_available_agents()
        summary_lines = ["Available Agents:"]
        
        for agent in agents:
            summary_lines.append(f"\n{agent['name']}:")
            summary_lines.append(f"  Description: {agent['description']}")
            summary_lines.append(f"  Tools: {', '.join(agent['tools'])}")
        
        return "\n".join(summary_lines)


def create_manager_agent(
    model_client: AzureOpenAIChatCompletionClient,
    max_turns: int = 10
) -> ManagerAgent:
    """
    Factory function to create a Manager Agent.
    
    Args:
        model_client: Azure OpenAI client
        max_turns: Maximum conversation turns
    
    Returns:
        ManagerAgent instance
    """
    return ManagerAgent(model_client, max_turns)
