"""API routes for the multi-agent system."""

import asyncio
import uuid
from datetime import datetime
from typing import Dict, Any

from flask import Blueprint, request, jsonify

from src.agents.manager_agent import ManagerAgent
from src.utils.logger import get_logger


logger = get_logger(__name__)

# Create blueprint for API routes
api_bp = Blueprint('api', __name__, url_prefix='/api')

# Global manager agent instance (will be set by the app)
_manager_agent: ManagerAgent = None


def set_manager_agent(manager: ManagerAgent):
    """Set the global manager agent instance."""
    global _manager_agent
    _manager_agent = manager


def get_manager_agent() -> ManagerAgent:
    """Get the global manager agent instance."""
    return _manager_agent


@api_bp.route('/health', methods=['GET'])
def health_check():
    """
    Health check endpoint.
    
    Returns:
        JSON response with system health status
    """
    try:
        manager = get_manager_agent()
        
        if manager is None:
            return jsonify({
                "status": "unhealthy",
                "message": "Manager agent not initialized"
            }), 503
        
        agents = manager.get_available_agents()
        
        return jsonify({
            "status": "healthy",
            "timestamp": datetime.now().isoformat(),
            "agents": agents,
            "agent_count": len(agents)
        }), 200
        
    except Exception as e:
        logger.error(f"Health check error: {e}", exc_info=True)
        return jsonify({
            "status": "unhealthy",
            "error": str(e)
        }), 500


@api_bp.route('/task', methods=['POST'])
def process_task():
    """
    Process a task request.
    
    Request Body:
        {
            "query": "user's natural language request",
            "context": {}  # optional additional context
        }
    
    Returns:
        JSON response with task results
    """
    try:
        # Validate request
        if not request.is_json:
            return jsonify({
                "success": False,
                "error": "Request must be JSON"
            }), 400
        
        data = request.get_json()
        
        if 'query' not in data:
            return jsonify({
                "success": False,
                "error": "Missing required field: query"
            }), 400
        
        query = data['query']
        context = data.get('context', {})
        
        logger.info(f"Processing task request: {query}")
        
        # Generate task ID
        task_id = str(uuid.uuid4())
        start_time = datetime.now()
        
        # Get manager agent
        manager = get_manager_agent()
        
        if manager is None:
            return jsonify({
                "success": False,
                "error": "Manager agent not initialized"
            }), 503
        
        # Process the request (run async function in sync context)
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        try:
            result = loop.run_until_complete(manager.process_request(query))
        finally:
            loop.close()
        
        # Calculate execution time
        execution_time = (datetime.now() - start_time).total_seconds()
        
        # Prepare response
        response = {
            "task_id": task_id,
            "status": "completed" if result["success"] else "failed",
            "query": query,
            "result": {
                "output": result.get("result", ""),
                "success": result["success"]
            },
            "execution_time": execution_time,
            "timestamp": datetime.now().isoformat()
        }
        
        if not result["success"]:
            response["result"]["error"] = result.get("error", "Unknown error")
        
        logger.info(f"Task {task_id} completed in {execution_time:.2f}s")
        
        return jsonify(response), 200
        
    except Exception as e:
        logger.error(f"Task processing error: {e}", exc_info=True)
        return jsonify({
            "success": False,
            "error": str(e),
            "timestamp": datetime.now().isoformat()
        }), 500


@api_bp.route('/agents', methods=['GET'])
def list_agents():
    """
    List all available agents and their capabilities.
    
    Returns:
        JSON response with agent information
    """
    try:
        manager = get_manager_agent()
        
        if manager is None:
            return jsonify({
                "success": False,
                "error": "Manager agent not initialized"
            }), 503
        
        agents = manager.get_available_agents()
        
        return jsonify({
            "success": True,
            "agents": agents,
            "count": len(agents)
        }), 200
        
    except Exception as e:
        logger.error(f"List agents error: {e}", exc_info=True)
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


@api_bp.route('/info', methods=['GET'])
def system_info():
    """
    Get system information.
    
    Returns:
        JSON response with system details
    """
    try:
        from src import __version__
        from src.config import get_settings
        
        settings = get_settings()
        manager = get_manager_agent()
        
        info = {
            "name": "Multi-Agent Task System",
            "version": __version__,
            "description": "Azure OpenAI powered multi-agent system for task automation",
            "deployment": settings.azure_openai_deployment,
            "initialized": manager is not None
        }
        
        if manager:
            agents = manager.get_available_agents()
            info["agents"] = [agent["name"] for agent in agents]
        
        return jsonify(info), 200
        
    except Exception as e:
        logger.error(f"System info error: {e}", exc_info=True)
        return jsonify({
            "error": str(e)
        }), 500


@api_bp.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    return jsonify({
        "error": "Endpoint not found",
        "message": str(error)
    }), 404


@api_bp.errorhandler(405)
def method_not_allowed(error):
    """Handle 405 errors."""
    return jsonify({
        "error": "Method not allowed",
        "message": str(error)
    }), 405


@api_bp.errorhandler(500)
def internal_error(error):
    """Handle 500 errors."""
    logger.error(f"Internal server error: {error}", exc_info=True)
    return jsonify({
        "error": "Internal server error",
        "message": "An unexpected error occurred"
    }), 500
