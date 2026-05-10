from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.syntax import Syntax
from rich.live import Live
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.theme import Theme

class DisplayManager:
    """Gère le rendu terminal Rich de manière élégante."""
    
    def __init__(self):
        custom_theme = Theme({
            "info": "cyan",
            "warning": "yellow",
            "error": "bold red",
            "success": "bold green",
            "llm": "bold magenta",
            "sec": "bold bright_white on red"
        })
        self.console = Console(theme=custom_theme)

    def print_banner(self):
        banner = """
[bold cyan]███╗   ██╗ ██████╗ ██████╗ ██╗  ██╗ █████╗  ██████╗██╗  ██╗[/bold cyan]
[bold cyan]████╗  ██║██╔═══██╗██╔══██╗██║  ██║██╔══██╗██╔════╝██║ ██╔╝[/bold cyan]
[bold cyan]██╔██╗ ██║██║   ██║██████╔╝███████║███████║██║     █████╔╝ [/bold cyan]
[bold cyan]██║╚██╗██║██║   ██║██╔══██╗██╔══██║██╔══██║██║     ██╔═██╗ [/bold cyan]
[bold cyan]██║ ╚████║╚██████╔╝██║  ██║██║  ██║██║  ██║╚██████╗██║  ██╗[/bold cyan]
[bold cyan]╚═╝  ╚═══╝ ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝[/bold cyan]
           [bold white]v1.0 - Offensive AI Assistant[/bold white]
        """
        self.console.print(banner)

    def show_analysis(self, tool: str, data: dict):
        table = Table(title=f"Analysis Results: {tool.upper()}", border_style="cyan")
        table.add_column("Property", style="bold")
        table.add_column("Value")
        
        for key, value in data.items():
            if isinstance(value, list):
                value = ", ".join(map(str, value))
            table.add_row(str(key), str(value))
            
        self.console.print(table)

    def show_llm_response(self, response: str, model: str):
        panel = Panel(
            response,
            title=f"[bold magenta]AI Advisor ({model})[/bold magenta]",
            border_style="magenta",
            padding=(1, 2)
        )
        self.console.print(panel)

    def show_error(self, message: str):
        self.console.print(f"[error]ERROR:[/error] {message}")

    def show_step(self, message: str):
        self.console.print(f"[info]→[/info] {message}")

    def status(self, message: str):
        return self.console.status(f"[info]{message}...[/info]", spinner="dots")
