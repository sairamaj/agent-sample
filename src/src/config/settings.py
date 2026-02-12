"""Configuration settings for the multi-agent system."""

import os
from typing import Optional
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore"
    )
    
    # Azure OpenAI Configuration
    azure_openai_endpoint: str = Field(
        ...,
        description="Azure OpenAI endpoint URL"
    )
    azure_openai_api_key: str = Field(
        ...,
        description="Azure OpenAI API key"
    )
    azure_openai_deployment: str = Field(
        default="gpt-4",
        description="Azure OpenAI deployment name"
    )
    azure_openai_api_version: str = Field(
        default="2024-06-01",
        description="Azure OpenAI API version"
    )
    
    # Azure Resource Configuration (Optional - for actual Azure SDK usage)
    azure_subscription_id: Optional[str] = Field(
        default=None,
        description="Azure subscription ID"
    )
    azure_tenant_id: Optional[str] = Field(
        default=None,
        description="Azure tenant ID"
    )
    azure_client_id: Optional[str] = Field(
        default=None,
        description="Azure client ID for service principal"
    )
    azure_client_secret: Optional[str] = Field(
        default=None,
        description="Azure client secret for service principal"
    )
    
    # Flask API Configuration
    flask_host: str = Field(
        default="0.0.0.0",
        description="Flask API host"
    )
    flask_port: int = Field(
        default=5000,
        description="Flask API port"
    )
    flask_debug: bool = Field(
        default=False,
        description="Flask debug mode"
    )
    
    # Logging Configuration
    log_level: str = Field(
        default="INFO",
        description="Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)"
    )
    
    # Agent Configuration
    agent_timeout: int = Field(
        default=300,
        description="Maximum time (seconds) for agent task execution"
    )
    max_turns: int = Field(
        default=10,
        description="Maximum conversation turns for agent chat"
    )


# Global settings instance
_settings: Optional[Settings] = None


def get_settings() -> Settings:
    """Get or create the global settings instance."""
    global _settings
    if _settings is None:
        _settings = Settings()
    return _settings


def reload_settings() -> Settings:
    """Reload settings from environment."""
    global _settings
    _settings = Settings()
    return _settings
