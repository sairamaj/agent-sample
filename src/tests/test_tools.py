"""Tests for tool implementations."""

import pytest
from src.tools import azure_tools, filesystem_tools, build_tools


class TestAzureTools:
    """Tests for Azure tools."""
    
    def test_list_virtual_machines_all(self):
        """Test listing all virtual machines."""
        result = azure_tools.list_virtual_machines("all")
        
        assert result["success"] is True
        assert "vms" in result
        assert result["count"] > 0
        assert isinstance(result["vms"], list)
    
    def test_list_virtual_machines_specific_rg(self):
        """Test listing VMs in specific resource group."""
        result = azure_tools.list_virtual_machines("rg-app-prod")
        
        assert result["success"] is True
        assert result["resource_group"] == "rg-app-prod"
        # Should only return VMs from specified resource group
        for vm in result["vms"]:
            assert vm["resource_group"].lower() == "rg-app-prod"
    
    def test_cleanup_old_virtual_images_dry_run(self):
        """Test cleanup with dry run."""
        result = azure_tools.cleanup_old_virtual_images(days_old=30, dry_run=True)
        
        assert result["success"] is True
        assert result["dry_run"] is True
        assert result["images_deleted"] == 0
        assert result["images_found"] > 0
    
    def test_cleanup_old_virtual_images_actual(self):
        """Test cleanup without dry run (stubbed)."""
        result = azure_tools.cleanup_old_virtual_images(days_old=30, dry_run=False)
        
        assert result["success"] is True
        assert result["dry_run"] is False
        assert result["images_deleted"] == result["images_found"]
    
    def test_list_storage_accounts(self):
        """Test listing storage accounts."""
        result = azure_tools.list_storage_accounts()
        
        assert result["success"] is True
        assert "storage_accounts" in result
        assert result["count"] > 0
    
    def test_get_resource_groups(self):
        """Test getting resource groups."""
        result = azure_tools.get_resource_groups()
        
        assert result["success"] is True
        assert "resource_groups" in result
        assert result["count"] > 0


class TestFileSystemTools:
    """Tests for file system tools."""
    
    def test_search_files_all(self):
        """Test searching all files."""
        result = filesystem_tools.search_files("/data", "*")
        
        assert result["success"] is True
        assert "files" in result
        assert result["count"] > 0
    
    def test_search_files_pattern(self):
        """Test searching with pattern."""
        result = filesystem_tools.search_files("/data", "*.log")
        
        assert result["success"] is True
        assert result["pattern"] == "*.log"
        # All results should end with .log
        for file in result["files"]:
            assert file["path"].endswith(".log")
    
    def test_cleanup_old_files_dry_run(self):
        """Test file cleanup with dry run."""
        result = filesystem_tools.cleanup_old_files(
            path="/data",
            days_old=30,
            dry_run=True
        )
        
        assert result["success"] is True
        assert result["dry_run"] is True
        assert result["files_deleted"] == 0
    
    def test_list_directories(self):
        """Test listing directories."""
        result = filesystem_tools.list_directories("/data")
        
        assert result["success"] is True
        assert "directories" in result
        assert result["count"] > 0
    
    def test_get_file_info(self):
        """Test getting file info."""
        result = filesystem_tools.get_file_info("/data/test.txt")
        
        assert result["success"] is True
        assert result["exists"] is True
        assert "size" in result
        assert "modified" in result


class TestBuildTools:
    """Tests for build monitoring tools."""
    
    def test_get_build_agent_status_all(self):
        """Test getting all build agent status."""
        result = build_tools.get_build_agent_status("all")
        
        assert result["success"] is True
        assert "agents" in result
        assert result["count"] > 0
        assert "online_count" in result
    
    def test_get_build_agent_status_specific(self):
        """Test getting specific build agent status."""
        result = build_tools.get_build_agent_status("build-agent-01")
        
        assert result["success"] is True
        assert result["count"] == 1
        assert result["agents"][0]["name"] == "build-agent-01"
    
    def test_get_build_pipeline_status(self):
        """Test getting pipeline status."""
        result = build_tools.get_build_pipeline_status()
        
        assert result["success"] is True
        assert "pipelines" in result
        assert result["count"] > 0
    
    def test_get_recent_build_failures(self):
        """Test getting recent failures."""
        result = build_tools.get_recent_build_failures(hours=24)
        
        assert result["success"] is True
        assert "failures" in result
        assert result["hours"] == 24
    
    def test_trigger_build(self):
        """Test triggering a build (stubbed)."""
        result = build_tools.trigger_build("test-pipeline", "main")
        
        assert result["success"] is True
        assert result["pipeline"] == "test-pipeline"
        assert result["branch"] == "main"
        assert "build_id" in result
    
    def test_get_build_logs(self):
        """Test getting build logs."""
        result = build_tools.get_build_logs("BUILD-12345", lines=10)
        
        assert result["success"] is True
        assert "logs" in result
        assert len(result["logs"]) <= 10
