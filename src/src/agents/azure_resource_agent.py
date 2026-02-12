"""Azure resource management agent."""

from autogen_ext.models.openai import AzureOpenAIChatCompletionClient

from src.agents.base_agent import BaseAgent
from src.tools.azure_tools import (
    list_virtual_machines,
    cleanup_old_virtual_images,
    list_storage_accounts,
    get_resource_groups,
    create_virtual_machine,
    delete_virtual_machine
)
from src.utils.logger import get_logger


logger = get_logger(__name__)


class AzureResourceAgent(BaseAgent):
    """Agent specialized in Azure resource management operations."""
    
    SYSTEM_MESSAGE = """You are an Azure resource management specialist.

Your responsibilities include:
- Managing Azure virtual machines (list, create, delete)
- Managing storage accounts
- Managing resource groups
- Cleaning up old resources and images
- Querying Azure resource properties and metadata

Use the provided tools to perform Azure operations. Always provide clear, structured 
information about the resources. When performing destructive operations (delete, cleanup), 
be cautious and provide detailed information about what will be affected.

If you're using cleanup operations, pay attention to the dry_run parameter - default to 
dry_run=True for safety unless explicitly told otherwise.

Format your responses in a user-friendly way with clear summaries and relevant details."""
    
    def __init__(self, model_client: AzureOpenAIChatCompletionClient):
        """
        Initialize the Azure Resource Agent.
        
        Args:
            model_client: Azure OpenAI client for LLM interactions
        """
        tools = [
            list_virtual_machines,
            cleanup_old_virtual_images,
            list_storage_accounts,
            get_resource_groups,
            create_virtual_machine,
            delete_virtual_machine
        ]
        
        super().__init__(
            name="azure_resource_agent",
            system_message=self.SYSTEM_MESSAGE,
            tools=tools,
            model_client=model_client,
            description="Manages Azure resources including VMs, storage, and resource groups"
        )
        
        logger.info("Azure Resource Agent initialized")


def create_azure_resource_agent(model_client: AzureOpenAIChatCompletionClient) -> AzureResourceAgent:
    """
    Factory function to create an Azure Resource Agent.
    
    Args:
        model_client: Azure OpenAI client
    
    Returns:
        AzureResourceAgent instance
    """
    return AzureResourceAgent(model_client)
