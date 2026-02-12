"""Azure resource management tools (stubbed implementations)."""

from typing import Annotated, Optional
from datetime import datetime, timedelta
import random

from src.utils.logger import get_logger


logger = get_logger(__name__)


def list_virtual_machines(
    resource_group: Annotated[str, "Resource group name, or 'all' for all groups"] = "all"
) -> dict:
    """
    List virtual machines in Azure subscription.
    
    Args:
        resource_group: Resource group name to filter VMs, or 'all' for all groups
    
    Returns:
        Dictionary containing success status, VM list, and count
    """
    logger.info(f"Listing virtual machines in resource group: {resource_group}")
    
    # Stubbed data - simulating real Azure VMs
    all_vms = [
        {
            "name": "app-vm-001",
            "resource_group": "rg-app-prod",
            "status": "Running",
            "size": "Standard_D2s_v3",
            "location": "eastus",
            "os_type": "Linux",
            "created": "2025-12-01"
        },
        {
            "name": "app-vm-002",
            "resource_group": "rg-app-prod",
            "status": "Running",
            "size": "Standard_D2s_v3",
            "location": "eastus",
            "os_type": "Linux",
            "created": "2025-12-01"
        },
        {
            "name": "db-vm-001",
            "resource_group": "rg-database-prod",
            "status": "Running",
            "size": "Standard_D4s_v3",
            "location": "eastus",
            "os_type": "Linux",
            "created": "2025-11-15"
        },
        {
            "name": "test-vm-001",
            "resource_group": "rg-test",
            "status": "Stopped",
            "size": "Standard_B2s",
            "location": "westus",
            "os_type": "Windows",
            "created": "2026-01-10"
        },
        {
            "name": "dev-vm-001",
            "resource_group": "rg-dev",
            "status": "Running",
            "size": "Standard_B2ms",
            "location": "westus",
            "os_type": "Linux",
            "created": "2026-01-20"
        }
    ]
    
    # Filter by resource group if specified
    if resource_group.lower() != "all":
        vms = [vm for vm in all_vms if vm["resource_group"].lower() == resource_group.lower()]
    else:
        vms = all_vms
    
    result = {
        "success": True,
        "vms": vms,
        "count": len(vms),
        "resource_group": resource_group
    }
    
    logger.info(f"Found {len(vms)} virtual machines")
    return result


def cleanup_old_virtual_images(
    days_old: Annotated[int, "Delete images older than this many days"] = 30,
    dry_run: Annotated[bool, "If true, only list without deleting"] = True
) -> dict:
    """
    Cleanup old virtual machine images based on age.
    
    Args:
        days_old: Delete images older than this many days
        dry_run: If True, only list images without deleting
    
    Returns:
        Dictionary containing cleanup results
    """
    logger.info(f"Cleaning up VM images older than {days_old} days (dry_run={dry_run})")
    
    # Stubbed data - simulating old VM images
    cutoff_date = datetime.now() - timedelta(days=days_old)
    
    all_images = [
        {"name": "ubuntu-20.04-old", "created": "2025-01-15", "size_gb": 30, "resource_group": "rg-images"},
        {"name": "centos-7-backup", "created": "2025-01-10", "size_gb": 45, "resource_group": "rg-images"},
        {"name": "windows-server-2019-old", "created": "2024-12-20", "size_gb": 127, "resource_group": "rg-images"},
        {"name": "app-snapshot-jan", "created": "2025-01-05", "size_gb": 80, "resource_group": "rg-app-prod"},
        {"name": "test-image-old", "created": "2024-11-30", "size_gb": 50, "resource_group": "rg-test"},
    ]
    
    # Filter old images
    old_images = [
        img for img in all_images
        if datetime.strptime(img["created"], "%Y-%m-%d") < cutoff_date
    ]
    
    result = {
        "success": True,
        "dry_run": dry_run,
        "days_old": days_old,
        "images_found": len(old_images),
        "images_deleted": 0 if dry_run else len(old_images),
        "total_size_gb": sum(img["size_gb"] for img in old_images),
        "images": old_images
    }
    
    if dry_run:
        logger.info(f"Dry run: Found {len(old_images)} old images (total {result['total_size_gb']} GB)")
    else:
        logger.info(f"Deleted {len(old_images)} old images (total {result['total_size_gb']} GB)")
    
    return result


def list_storage_accounts(
    resource_group: Annotated[str, "Resource group name, or 'all' for all groups"] = "all"
) -> dict:
    """
    List storage accounts in Azure subscription.
    
    Args:
        resource_group: Resource group name to filter, or 'all' for all groups
    
    Returns:
        Dictionary containing storage account list
    """
    logger.info(f"Listing storage accounts in resource group: {resource_group}")
    
    # Stubbed data
    all_accounts = [
        {
            "name": "appstorprod001",
            "resource_group": "rg-app-prod",
            "location": "eastus",
            "sku": "Standard_LRS",
            "kind": "StorageV2",
            "https_only": True
        },
        {
            "name": "dbbackupstorage",
            "resource_group": "rg-database-prod",
            "location": "eastus",
            "sku": "Standard_GRS",
            "kind": "StorageV2",
            "https_only": True
        },
        {
            "name": "teststorage001",
            "resource_group": "rg-test",
            "location": "westus",
            "sku": "Standard_LRS",
            "kind": "StorageV2",
            "https_only": True
        }
    ]
    
    # Filter by resource group
    if resource_group.lower() != "all":
        accounts = [acc for acc in all_accounts if acc["resource_group"].lower() == resource_group.lower()]
    else:
        accounts = all_accounts
    
    result = {
        "success": True,
        "storage_accounts": accounts,
        "count": len(accounts),
        "resource_group": resource_group
    }
    
    logger.info(f"Found {len(accounts)} storage accounts")
    return result


def get_resource_groups() -> dict:
    """
    List all resource groups in the Azure subscription.
    
    Returns:
        Dictionary containing resource group list
    """
    logger.info("Listing resource groups")
    
    # Stubbed data
    resource_groups = [
        {"name": "rg-app-prod", "location": "eastus", "tags": {"env": "production", "app": "myapp"}},
        {"name": "rg-database-prod", "location": "eastus", "tags": {"env": "production", "type": "database"}},
        {"name": "rg-test", "location": "westus", "tags": {"env": "test"}},
        {"name": "rg-dev", "location": "westus", "tags": {"env": "development"}},
        {"name": "rg-images", "location": "eastus", "tags": {"type": "shared-resources"}},
    ]
    
    result = {
        "success": True,
        "resource_groups": resource_groups,
        "count": len(resource_groups)
    }
    
    logger.info(f"Found {len(resource_groups)} resource groups")
    return result


def create_virtual_machine(
    name: Annotated[str, "VM name"],
    resource_group: Annotated[str, "Resource group name"],
    size: Annotated[str, "VM size (e.g., Standard_B2s)"] = "Standard_B2s",
    location: Annotated[str, "Azure region"] = "eastus"
) -> dict:
    """
    Create a new virtual machine (stubbed - does not actually create).
    
    Args:
        name: Name for the new VM
        resource_group: Resource group to create VM in
        size: VM size/SKU
        location: Azure region
    
    Returns:
        Dictionary containing creation result
    """
    logger.info(f"Creating VM '{name}' in resource group '{resource_group}'")
    
    # Stubbed response
    result = {
        "success": True,
        "vm": {
            "name": name,
            "resource_group": resource_group,
            "status": "Creating",
            "size": size,
            "location": location,
            "os_type": "Linux",
            "created": datetime.now().strftime("%Y-%m-%d")
        },
        "message": f"VM '{name}' creation initiated (stubbed)"
    }
    
    logger.info(f"VM '{name}' created successfully (stubbed)")
    return result


def delete_virtual_machine(
    name: Annotated[str, "VM name"],
    resource_group: Annotated[str, "Resource group name"]
) -> dict:
    """
    Delete a virtual machine (stubbed - does not actually delete).
    
    Args:
        name: Name of the VM to delete
        resource_group: Resource group containing the VM
    
    Returns:
        Dictionary containing deletion result
    """
    logger.info(f"Deleting VM '{name}' from resource group '{resource_group}'")
    
    # Stubbed response
    result = {
        "success": True,
        "vm_name": name,
        "resource_group": resource_group,
        "message": f"VM '{name}' deleted successfully (stubbed)"
    }
    
    logger.info(f"VM '{name}' deleted (stubbed)")
    return result
