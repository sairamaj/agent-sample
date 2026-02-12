"""Console application for the multi-agent task system."""

import asyncio
import sys
from typing import Optional

from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from rich.progress import Progress, SpinnerColumn, TextColumn

from src.config import get_settings
from src.utils.logger import configure_logging, get_logger
from src.utils.llm_client import get_llm_client
from src.agents.manager_agent import create_manager_agent


# Initialize rich console for colored output
console = Console()
logger = get_logger(__name__)


class ConsoleApp:
    """Interactive console application for the multi-agent system."""
    
    def __init__(self):
        """Initialize the console application."""
        self.settings = get_settings()
        self.manager = None
        self.running = False
    
    async def initialize(self):
        """Initialize the manager agent and all components."""
        try:
            console.print("\n[bold blue]Initializing Multi-Agent Task System...[/bold blue]")
            
            # Get LLM client
            llm_client = get_llm_client(use_aad_auth=False)
            
            # Create manager agent
            self.manager = create_manager_agent(
                model_client=llm_client,
                max_turns=self.settings.max_turns
            )
            
            console.print("[bold green]✓ System initialized successfully![/bold green]\n")
            
            # Display available agents
            self._display_agents()
            
        except Exception as e:
            console.print(f"[bold red]✗ Initialization failed: {e}[/bold red]")
            logger.error(f"Initialization error: {e}", exc_info=True)
            sys.exit(1)
    
    def _display_agents(self):
        """Display information about available agents."""
        agents = self.manager.get_available_agents()
        
        console.print(Panel.fit(
            "[bold]Available Specialized Agents:[/bold]\n\n"
            + "\n".join([
                f"• [cyan]{agent['name']}[/cyan]: {agent['description']}"
                for agent in agents
            ]),
            title="Agent System",
            border_style="blue"
        ))
    
    def _display_welcome(self):
        """Display welcome message and instructions."""
        welcome_text = """
# Multi-Agent Task System

Welcome! This system uses specialized AI agents to help you with:

- **Azure Resources**: Manage VMs, storage accounts, and resource groups
- **File Systems**: Search, cleanup, and organize files
- **Build Agents**: Monitor build pipelines and agent status

## Example Commands:

- "give me application virtual machines"
- "cleanup old virtual images"
- "show build agent status"
- "search for log files in /data/logs"
- "list resource groups"

## Commands:

- Type your request and press Enter
- Type `help` for more examples
- Type `agents` to see available agents
- Type `exit` or `quit` to exit
"""
        console.print(Panel(Markdown(welcome_text), border_style="green"))
    
    def _display_help(self):
        """Display help information."""
        help_text = """
# Help - Example Commands

## Azure Resources:
- "list all virtual machines"
- "give me VMs in rg-app-prod"
- "cleanup old virtual images older than 30 days"
- "list storage accounts"
- "show resource groups"

## File System:
- "search for log files in /data"
- "find all .tmp files in /temp"
- "cleanup old files in /logs older than 7 days"
- "list directories in /data"

## Build Agents:
- "show build agent status"
- "get build pipeline status"
- "show recent build failures"
- "get logs for build BUILD-12345"

## General:
- `help` - Show this help message
- `agents` - List available agents
- `exit` or `quit` - Exit the application
"""
        console.print(Panel(Markdown(help_text), border_style="yellow"))
    
    async def _process_query(self, query: str) -> Optional[str]:
        """
        Process a user query.
        
        Args:
            query: User's query string
        
        Returns:
            Response string or None if error
        """
        try:
            with Progress(
                SpinnerColumn(),
                TextColumn("[progress.description]{task.description}"),
                console=console,
                transient=True
            ) as progress:
                progress.add_task(description="Processing your request...", total=None)
                
                # Process with manager agent
                result = await self.manager.process_request(query)
            
            if result["success"]:
                return result["result"]
            else:
                console.print(f"[bold red]Error:[/bold red] {result.get('error', 'Unknown error')}")
                return None
                
        except Exception as e:
            console.print(f"[bold red]Error processing query:[/bold red] {e}")
            logger.error(f"Query processing error: {e}", exc_info=True)
            return None
    
    async def run(self):
        """Run the interactive console application."""
        self.running = True
        
        # Display welcome message
        self._display_welcome()
        
        while self.running:
            try:
                # Get user input
                console.print("\n[bold cyan]Enter your request[/bold cyan] (or 'exit' to quit):")
                user_input = console.input("[bold green]>[/bold green] ").strip()
                
                if not user_input:
                    continue
                
                # Handle special commands
                lower_input = user_input.lower()
                
                if lower_input in ['exit', 'quit', 'q']:
                    console.print("\n[bold blue]Goodbye![/bold blue]\n")
                    self.running = False
                    break
                
                elif lower_input == 'help':
                    self._display_help()
                    continue
                
                elif lower_input == 'agents':
                    self._display_agents()
                    continue
                
                # Process the query
                console.print()
                response = await self._process_query(user_input)
                
                if response:
                    console.print("\n[bold]Results:[/bold]")
                    console.print(Panel(
                        Markdown(response) if response else "No response",
                        border_style="green"
                    ))
                    
            except KeyboardInterrupt:
                console.print("\n\n[yellow]Interrupted by user[/yellow]")
                console.print("[bold blue]Goodbye![/bold blue]\n")
                self.running = False
                break
            
            except EOFError:
                console.print("\n[bold blue]Goodbye![/bold blue]\n")
                self.running = False
                break
            
            except Exception as e:
                console.print(f"\n[bold red]Unexpected error:[/bold red] {e}")
                logger.error(f"Console error: {e}", exc_info=True)


async def main():
    """Main entry point for the console application."""
    # Configure logging
    configure_logging()
    
    try:
        # Create and run the console app
        app = ConsoleApp()
        await app.initialize()
        await app.run()
        
    except Exception as e:
        console.print(f"\n[bold red]Fatal error:[/bold red] {e}")
        logger.error(f"Fatal error: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    # Run the async main function
    asyncio.run(main())
