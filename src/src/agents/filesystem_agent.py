"""File system operations agent."""

from autogen_ext.models.openai import AzureOpenAIChatCompletionClient

from src.agents.base_agent import BaseAgent
from src.tools.filesystem_tools import (
    search_files,
    cleanup_old_files,
    list_directories,
    create_directory,
    delete_directory,
    get_file_info
)
from src.utils.logger import get_logger


logger = get_logger(__name__)


class FileSystemAgent(BaseAgent):
    """Agent specialized in file system operations."""
    
    SYSTEM_MESSAGE = """You are a file system management specialist.

Your responsibilities include:
- Searching for files and directories
- Managing file and directory operations (create, delete, list)
- Cleaning up old files based on criteria
- Retrieving file information and metadata
- Organizing file system structure

Use the provided tools to perform file system operations. Always provide clear information 
about file paths, sizes, and dates. When performing destructive operations (delete, cleanup), 
be very cautious and provide detailed information about what will be affected.

For cleanup operations, always use dry_run=True by default unless explicitly told to actually 
delete files. This ensures safety and allows users to review what would be deleted.

Format your responses in a user-friendly way with clear summaries, file counts, and size 
information where relevant."""
    
    def __init__(self, model_client: AzureOpenAIChatCompletionClient):
        """
        Initialize the File System Agent.
        
        Args:
            model_client: Azure OpenAI client for LLM interactions
        """
        tools = [
            search_files,
            cleanup_old_files,
            list_directories,
            create_directory,
            delete_directory,
            get_file_info
        ]
        
        super().__init__(
            name="filesystem_agent",
            system_message=self.SYSTEM_MESSAGE,
            tools=tools,
            model_client=model_client,
            description="Manages file system operations including search, cleanup, and organization"
        )
        
        logger.info("File System Agent initialized")


def create_filesystem_agent(model_client: AzureOpenAIChatCompletionClient) -> FileSystemAgent:
    """
    Factory function to create a File System Agent.
    
    Args:
        model_client: Azure OpenAI client
    
    Returns:
        FileSystemAgent instance
    """
    return FileSystemAgent(model_client)
