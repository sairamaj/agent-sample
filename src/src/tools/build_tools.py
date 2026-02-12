"""Build agent monitoring tools (stubbed implementations)."""

from typing import Annotated, List, Optional
from datetime import datetime, timedelta
import random

from src.utils.logger import get_logger


logger = get_logger(__name__)


def get_build_agent_status(
    agent_name: Annotated[str, "Build agent name or 'all' for all agents"] = "all"
) -> dict:
    """
    Get the status of build agents.
    
    Args:
        agent_name: Specific agent name or 'all' for all agents
    
    Returns:
        Dictionary containing build agent status information
    """
    logger.info(f"Getting build agent status for: {agent_name}")
    
    # Stubbed data - simulating build agent status
    all_agents = [
        {
            "name": "build-agent-01",
            "status": "online",
            "jobs_running": 2,
            "jobs_queued": 1,
            "last_heartbeat": "2026-02-09 23:45:30",
            "cpu_usage": 65.5,
            "memory_usage": 4096,
            "version": "3.2.1"
        },
        {
            "name": "build-agent-02",
            "status": "online",
            "jobs_running": 0,
            "jobs_queued": 0,
            "last_heartbeat": "2026-02-09 23:45:28",
            "cpu_usage": 12.3,
            "memory_usage": 1024,
            "version": "3.2.1"
        },
        {
            "name": "build-agent-03",
            "status": "offline",
            "jobs_running": 0,
            "jobs_queued": 0,
            "last_heartbeat": "2026-02-09 18:30:00",
            "cpu_usage": 0.0,
            "memory_usage": 0,
            "version": "3.2.0"
        },
        {
            "name": "build-agent-04",
            "status": "online",
            "jobs_running": 1,
            "jobs_queued": 3,
            "last_heartbeat": "2026-02-09 23:45:32",
            "cpu_usage": 78.9,
            "memory_usage": 6144,
            "version": "3.2.1"
        }
    ]
    
    # Filter by agent name if specified
    if agent_name.lower() != "all":
        agents = [a for a in all_agents if a["name"].lower() == agent_name.lower()]
    else:
        agents = all_agents
    
    result = {
        "success": True,
        "agents": agents,
        "count": len(agents),
        "online_count": sum(1 for a in agents if a["status"] == "online"),
        "total_jobs_running": sum(a["jobs_running"] for a in agents),
        "total_jobs_queued": sum(a["jobs_queued"] for a in agents)
    }
    
    logger.info(f"Found {len(agents)} build agents ({result['online_count']} online)")
    return result


def get_build_pipeline_status(
    pipeline_name: Annotated[str, "Pipeline name or 'all' for all pipelines"] = "all"
) -> dict:
    """
    Get the status of build pipelines.
    
    Args:
        pipeline_name: Specific pipeline name or 'all' for all pipelines
    
    Returns:
        Dictionary containing pipeline status information
    """
    logger.info(f"Getting build pipeline status for: {pipeline_name}")
    
    # Stubbed data
    all_pipelines = [
        {
            "name": "main-ci-pipeline",
            "status": "running",
            "last_build": "2026-02-09 23:30:00",
            "last_result": "success",
            "duration_seconds": 420,
            "branch": "main",
            "triggered_by": "commit"
        },
        {
            "name": "dev-ci-pipeline",
            "status": "queued",
            "last_build": "2026-02-09 22:15:00",
            "last_result": "success",
            "duration_seconds": 380,
            "branch": "develop",
            "triggered_by": "commit"
        },
        {
            "name": "release-pipeline",
            "status": "idle",
            "last_build": "2026-02-08 15:00:00",
            "last_result": "success",
            "duration_seconds": 1200,
            "branch": "release/v2.1",
            "triggered_by": "manual"
        },
        {
            "name": "test-automation",
            "status": "running",
            "last_build": "2026-02-09 23:40:00",
            "last_result": "failed",
            "duration_seconds": 180,
            "branch": "main",
            "triggered_by": "schedule"
        }
    ]
    
    # Filter by pipeline name
    if pipeline_name.lower() != "all":
        pipelines = [p for p in all_pipelines if p["name"].lower() == pipeline_name.lower()]
    else:
        pipelines = all_pipelines
    
    result = {
        "success": True,
        "pipelines": pipelines,
        "count": len(pipelines),
        "running_count": sum(1 for p in pipelines if p["status"] == "running"),
        "queued_count": sum(1 for p in pipelines if p["status"] == "queued")
    }
    
    logger.info(f"Found {len(pipelines)} pipelines ({result['running_count']} running, {result['queued_count']} queued)")
    return result


def get_recent_build_failures(
    hours: Annotated[int, "Number of hours to look back"] = 24,
    limit: Annotated[int, "Maximum number of failures to return"] = 10
) -> dict:
    """
    Get recent build failures within the specified time window.
    
    Args:
        hours: Number of hours to look back
        limit: Maximum number of failures to return
    
    Returns:
        Dictionary containing recent build failures
    """
    logger.info(f"Getting build failures from last {hours} hours (limit: {limit})")
    
    # Stubbed data
    failures = [
        {
            "pipeline": "test-automation",
            "build_id": "12345",
            "timestamp": "2026-02-09 23:40:00",
            "branch": "main",
            "error": "Unit tests failed: 3 tests failing",
            "duration_seconds": 180
        },
        {
            "pipeline": "main-ci-pipeline",
            "build_id": "12340",
            "timestamp": "2026-02-09 18:20:00",
            "branch": "main",
            "error": "Compilation error in module 'auth'",
            "duration_seconds": 120
        },
        {
            "pipeline": "dev-ci-pipeline",
            "build_id": "12335",
            "timestamp": "2026-02-09 14:30:00",
            "branch": "feature/new-api",
            "error": "Linting errors: 15 issues found",
            "duration_seconds": 90
        }
    ]
    
    # Limit results
    failures = failures[:limit]
    
    result = {
        "success": True,
        "failures": failures,
        "count": len(failures),
        "hours": hours,
        "limit": limit
    }
    
    logger.info(f"Found {len(failures)} build failures in last {hours} hours")
    return result


def trigger_build(
    pipeline_name: Annotated[str, "Pipeline name to trigger"],
    branch: Annotated[str, "Branch to build"] = "main",
    parameters: Annotated[Optional[dict], "Optional build parameters"] = None
) -> dict:
    """
    Trigger a build pipeline (stubbed - does not actually trigger).
    
    Args:
        pipeline_name: Name of the pipeline to trigger
        branch: Branch to build
        parameters: Optional build parameters
    
    Returns:
        Dictionary containing trigger result
    """
    logger.info(f"Triggering build for pipeline '{pipeline_name}' on branch '{branch}'")
    
    # Stubbed response
    build_id = f"BUILD-{random.randint(10000, 99999)}"
    
    result = {
        "success": True,
        "pipeline": pipeline_name,
        "branch": branch,
        "build_id": build_id,
        "status": "queued",
        "queued_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "parameters": parameters or {},
        "message": f"Build {build_id} queued successfully (stubbed)"
    }
    
    logger.info(f"Build {build_id} triggered for pipeline '{pipeline_name}' (stubbed)")
    return result


def cancel_build(
    build_id: Annotated[str, "Build ID to cancel"]
) -> dict:
    """
    Cancel a running build (stubbed - does not actually cancel).
    
    Args:
        build_id: ID of the build to cancel
    
    Returns:
        Dictionary containing cancellation result
    """
    logger.info(f"Cancelling build {build_id}")
    
    # Stubbed response
    result = {
        "success": True,
        "build_id": build_id,
        "previous_status": "running",
        "new_status": "cancelled",
        "message": f"Build {build_id} cancelled successfully (stubbed)"
    }
    
    logger.info(f"Build {build_id} cancelled (stubbed)")
    return result


def get_build_logs(
    build_id: Annotated[str, "Build ID"],
    lines: Annotated[int, "Number of log lines to retrieve"] = 50
) -> dict:
    """
    Get build logs for a specific build.
    
    Args:
        build_id: Build ID
        lines: Number of log lines to retrieve
    
    Returns:
        Dictionary containing build logs
    """
    logger.info(f"Getting logs for build {build_id} (last {lines} lines)")
    
    # Stubbed log data
    log_lines = [
        "[2026-02-09 23:30:00] Build started",
        "[2026-02-09 23:30:05] Cloning repository...",
        "[2026-02-09 23:30:10] Repository cloned successfully",
        "[2026-02-09 23:30:15] Installing dependencies...",
        "[2026-02-09 23:31:30] Dependencies installed",
        "[2026-02-09 23:31:35] Running build...",
        "[2026-02-09 23:33:00] Build completed successfully",
        "[2026-02-09 23:33:05] Running tests...",
        "[2026-02-09 23:35:00] Tests passed: 245/245",
        "[2026-02-09 23:35:05] Build finished successfully"
    ]
    
    # Limit to requested number of lines
    log_lines = log_lines[-lines:]
    
    result = {
        "success": True,
        "build_id": build_id,
        "lines_requested": lines,
        "lines_returned": len(log_lines),
        "logs": log_lines
    }
    
    logger.info(f"Retrieved {len(log_lines)} log lines for build {build_id}")
    return result
