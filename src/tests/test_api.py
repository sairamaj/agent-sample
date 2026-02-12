"""Tests for API endpoints."""

import pytest
from unittest.mock import Mock, patch, AsyncMock
from src.api.app import create_app


@pytest.fixture
def client():
    """Create test client."""
    with patch('src.api.app.create_manager_agent') as mock_create:
        # Mock the manager agent
        mock_manager = Mock()
        mock_manager.get_available_agents.return_value = [
            {"name": "test_agent", "description": "Test", "tools": ["tool1"], "tool_count": 1}
        ]
        
        async def mock_process(query):
            return {
                "success": True,
                "result": f"Processed: {query}",
                "messages": []
            }
        
        mock_manager.process_request = mock_process
        mock_create.return_value = mock_manager
        
        app = create_app()
        app.config['TESTING'] = True
        
        with app.test_client() as client:
            yield client


def test_root_endpoint(client):
    """Test root endpoint."""
    response = client.get('/')
    assert response.status_code == 200
    data = response.get_json()
    assert data["name"] == "Multi-Agent Task System API"
    assert "endpoints" in data


def test_health_check(client):
    """Test health check endpoint."""
    response = client.get('/api/health')
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "healthy"
    assert "agents" in data


def test_list_agents(client):
    """Test list agents endpoint."""
    response = client.get('/api/agents')
    assert response.status_code == 200
    data = response.get_json()
    assert data["success"] is True
    assert "agents" in data
    assert data["count"] > 0


def test_system_info(client):
    """Test system info endpoint."""
    response = client.get('/api/info')
    assert response.status_code == 200
    data = response.get_json()
    assert "name" in data
    assert "version" in data


def test_process_task_valid(client):
    """Test processing a valid task."""
    response = client.post(
        '/api/task',
        json={"query": "list virtual machines"}
    )
    assert response.status_code == 200
    data = response.get_json()
    assert "task_id" in data
    assert data["status"] in ["completed", "failed"]
    assert "result" in data


def test_process_task_missing_query(client):
    """Test processing task without query."""
    response = client.post('/api/task', json={})
    assert response.status_code == 400
    data = response.get_json()
    assert data["success"] is False
    assert "error" in data


def test_process_task_invalid_json(client):
    """Test processing task with invalid JSON."""
    response = client.post(
        '/api/task',
        data="not json",
        content_type='application/json'
    )
    assert response.status_code in [400, 415]


def test_not_found(client):
    """Test 404 error handling."""
    response = client.get('/api/nonexistent')
    assert response.status_code == 404
