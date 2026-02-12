"""Tests for agent implementations."""

import pytest
from unittest.mock import Mock, AsyncMock
from src.agents.base_agent import BaseAgent
from src.agents.azure_resource_agent import AzureResourceAgent
from src.agents.filesystem_agent import FileSystemAgent
from src.agents.build_monitor_agent import BuildMonitorAgent


@pytest.fixture
def mock_llm_client():
    """Create a mock LLM client."""
    return Mock()


def test_base_agent_initialization(mock_llm_client):
    """Test base agent initialization."""
    def dummy_tool():
        return {"success": True}
    
    agent = BaseAgent(
        name="test_agent",
        system_message="Test system message",
        tools=[dummy_tool],
        model_client=mock_llm_client,
        description="Test agent"
    )
    
    assert agent.name == "test_agent"
    assert agent.description == "Test agent"
    assert len(agent.tools) == 1
    assert agent.agent is not None


def test_azure_resource_agent_initialization(mock_llm_client):
    """Test Azure Resource Agent initialization."""
    agent = AzureResourceAgent(mock_llm_client)
    
    assert agent.name == "azure_resource_agent"
    assert len(agent.tools) > 0
    capabilities = agent.get_capabilities()
    assert capabilities["name"] == "azure_resource_agent"
    assert capabilities["tool_count"] > 0


def test_filesystem_agent_initialization(mock_llm_client):
    """Test File System Agent initialization."""
    agent = FileSystemAgent(mock_llm_client)
    
    assert agent.name == "filesystem_agent"
    assert len(agent.tools) > 0
    capabilities = agent.get_capabilities()
    assert capabilities["name"] == "filesystem_agent"
    assert capabilities["tool_count"] > 0


def test_build_monitor_agent_initialization(mock_llm_client):
    """Test Build Monitor Agent initialization."""
    agent = BuildMonitorAgent(mock_llm_client)
    
    assert agent.name == "build_monitor_agent"
    assert len(agent.tools) > 0
    capabilities = agent.get_capabilities()
    assert capabilities["name"] == "build_monitor_agent"
    assert capabilities["tool_count"] > 0


def test_agent_capabilities(mock_llm_client):
    """Test agent capabilities retrieval."""
    agent = AzureResourceAgent(mock_llm_client)
    capabilities = agent.get_capabilities()
    
    assert "name" in capabilities
    assert "description" in capabilities
    assert "tools" in capabilities
    assert "tool_count" in capabilities
    assert isinstance(capabilities["tools"], list)
    assert capabilities["tool_count"] == len(capabilities["tools"])
