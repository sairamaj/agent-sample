"""Azure OpenAI client wrapper for agent usage."""

from typing import Optional
from autogen_ext.models.openai import AzureOpenAIChatCompletionClient
from azure.identity import DefaultAzureCredential, get_bearer_token_provider

from src.config import get_settings
from src.utils.logger import get_logger


logger = get_logger(__name__)


class LLMClientManager:
    """Manager for Azure OpenAI client instances."""
    
    def __init__(self):
        """Initialize the LLM client manager."""
        self._client: Optional[AzureOpenAIChatCompletionClient] = None
        self._settings = get_settings()
    
    def get_client(self, use_aad_auth: bool = False) -> AzureOpenAIChatCompletionClient:
        """
        Get or create an Azure OpenAI client.
        
        Args:
            use_aad_auth: If True, use Azure AD authentication instead of API key.
                         Requires proper Azure credentials to be configured.
        
        Returns:
            AzureOpenAIChatCompletionClient instance
        """
        if self._client is not None:
            return self._client
        
        logger.info(f"Initializing Azure OpenAI client with deployment: {self._settings.azure_openai_deployment}")
        
        try:
            # Define model capabilities for GPT-4 family models
            # Adjust these based on your actual model capabilities
            model_info = {
                "vision": True,  # Set to True if using GPT-4 Vision or GPT-4o
                "function_calling": True,  # GPT-4 supports function calling
                "json_output": True,  # GPT-4 supports JSON mode
                "family": "gpt-4",  # Model family
                "structured_output": True,  # GPT-4 supports structured output
            }
            
            if use_aad_auth:
                # Use Azure AD authentication (recommended for production)
                logger.info("Using Azure AD authentication")
                token_provider = get_bearer_token_provider(
                    DefaultAzureCredential(),
                    "https://cognitiveservices.azure.com/.default"
                )
                
                self._client = AzureOpenAIChatCompletionClient(
                    model=self._settings.azure_openai_deployment,
                    azure_deployment=self._settings.azure_openai_deployment,
                    api_version=self._settings.azure_openai_api_version,
                    azure_endpoint=self._settings.azure_openai_endpoint,
                    azure_ad_token_provider=token_provider,
                    model_info=model_info
                )
            else:
                # Use API key authentication
                logger.info("Using API key authentication")
                self._client = AzureOpenAIChatCompletionClient(
                    model=self._settings.azure_openai_deployment,
                    azure_deployment=self._settings.azure_openai_deployment,
                    api_version=self._settings.azure_openai_api_version,
                    azure_endpoint=self._settings.azure_openai_endpoint,
                    api_key=self._settings.azure_openai_api_key,
                    model_info=model_info
                )
            
            logger.info("Azure OpenAI client initialized successfully")
            return self._client
            
        except Exception as e:
            logger.error(f"Failed to initialize Azure OpenAI client: {e}")
            raise
    
    def reset_client(self):
        """Reset the client instance (useful for testing or reconfiguration)."""
        self._client = None
        logger.info("LLM client reset")


# Global client manager instance
_client_manager: Optional[LLMClientManager] = None


def get_llm_client(use_aad_auth: bool = False) -> AzureOpenAIChatCompletionClient:
    """
    Get the global Azure OpenAI client instance.
    
    Args:
        use_aad_auth: If True, use Azure AD authentication instead of API key
    
    Returns:
        AzureOpenAIChatCompletionClient instance
    """
    global _client_manager
    if _client_manager is None:
        _client_manager = LLMClientManager()
    return _client_manager.get_client(use_aad_auth=use_aad_auth)


def reset_llm_client():
    """Reset the global LLM client (useful for testing)."""
    global _client_manager
    if _client_manager is not None:
        _client_manager.reset_client()
