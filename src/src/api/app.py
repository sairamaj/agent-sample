"""Flask application for the multi-agent system API."""

import sys
from flask import Flask
from flask_cors import CORS

from src.config import get_settings
from src.utils.logger import configure_logging, get_logger
from src.utils.llm_client import get_llm_client
from src.agents.manager_agent import create_manager_agent
from src.api.routes import api_bp, set_manager_agent


logger = get_logger(__name__)


def create_app() -> Flask:
    """
    Create and configure the Flask application.
    
    Returns:
        Configured Flask app instance
    """
    # Configure logging
    configure_logging()
    
    # Create Flask app
    app = Flask(__name__)
    
    # Load settings
    settings = get_settings()
    
    # Configure CORS
    CORS(app, resources={
        r"/api/*": {
            "origins": "*",  # Configure this properly in production
            "methods": ["GET", "POST", "OPTIONS"],
            "allow_headers": ["Content-Type"]
        }
    })
    
    # Register blueprints
    app.register_blueprint(api_bp)
    
    # Initialize manager agent
    try:
        logger.info("Initializing manager agent...")
        llm_client = get_llm_client(use_aad_auth=False)
        manager = create_manager_agent(
            model_client=llm_client,
            max_turns=settings.max_turns
        )
        set_manager_agent(manager)
        logger.info("Manager agent initialized successfully")
        
    except Exception as e:
        logger.error(f"Failed to initialize manager agent: {e}", exc_info=True)
        sys.exit(1)
    
    # Root endpoint
    @app.route('/')
    def index():
        """Root endpoint."""
        return {
            "name": "Multi-Agent Task System API",
            "version": "0.1.0",
            "status": "running",
            "endpoints": {
                "health": "/api/health",
                "task": "/api/task (POST)",
                "agents": "/api/agents",
                "info": "/api/info"
            }
        }
    
    return app


def main():
    """Main entry point for running the Flask API."""
    settings = get_settings()
    
    logger.info("Starting Multi-Agent Task System API...")
    logger.info(f"Host: {settings.flask_host}, Port: {settings.flask_port}")
    
    # Create app
    app = create_app()
    
    # Run the app
    app.run(
        host=settings.flask_host,
        port=settings.flask_port,
        debug=settings.flask_debug
    )


if __name__ == "__main__":
    main()
