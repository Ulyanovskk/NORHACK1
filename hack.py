#!/usr/bin/env python3
import sys
import os
import subprocess
import click
from dotenv import load_dotenv

# Import local modules
from core.session import SessionManager
from core.analyzer import OutputAnalyzer
from core.display import DisplayManager
from core.router import LLMRouter
from llm.claude_client import ClaudeClient
from llm.deepseek_client import DeepSeekClient

# Load env variables
load_dotenv()

class NorHack:
    def __init__(self):
        self.session = SessionManager()
        self.analyzer = OutputAnalyzer()
        self.display = DisplayManager()
        self.router = LLMRouter()
        
        # Lazy load clients only when needed
        self._claude = None
        self._deepseek = None

    @property
    def claude(self):
        if not self._claude:
            self._claude = ClaudeClient()
        return self._claude

    @property
    def deepseek(self):
        if not self._deepseek:
            self._deepseek = DeepSeekClient()
        return self._deepseek

    def process_output(self, output: str, tool_hint: str = None):
        """Pipeline de traitement : Parse -> Analyse AI -> Display."""
        with self.display.status("Analyzing output"):
            analysis = self.analyzer.analyze(output, tool_hint)
        
        if analysis["success"]:
            self.display.show_analysis(analysis["tool"], analysis["data"])
            
            # Update session
            if "target" in analysis["data"] and analysis["data"]["target"]:
                self.session.update_target(analysis["data"]["target"])
            
            self.session.add_finding(analysis["tool"], "scan_result", analysis["data"])
            
            # Route to AI
            task_type = "analysis" if analysis["tool"] == "nmap" else "web_recon"
            llm_type = self.router.route(task_type)
            prompt_path = self.router.get_prompt_path(task_type)
            
            with open(prompt_path, 'r') as f:
                prompt_template = f.read()
            
            context = self.session.get_context()
            user_prompt = prompt_template.format(context=context, output=output[:2000])
            
            with open(self.router.get_prompt_path("system"), 'r') as f:
                system_prompt = f.read()

            with self.display.status(f"Consulting {llm_type.upper()}"):
                client = self.claude if llm_type == "claude" else self.deepseek
                response = client.query(system_prompt, user_prompt)
            
            self.display.show_llm_response(response, llm_type)
        else:
            self.display.show_error(f"Analysis failed: {analysis.get('error')}")

@click.command(context_settings=dict(ignore_unknown_options=True))
@click.argument('cmd_args', nargs=-1, type=click.UNPROCESSED)
def main(cmd_args):
    """NORHACK - AI Powered Pentest Assistant"""
    nh = NorHack()
    nh.display.print_banner()

    # Check for Pipe mode
    if not sys.stdin.isatty():
        nh.display.show_step("Pipe mode detected")
        output = sys.stdin.read()
        if output.strip():
            nh.process_output(output)
        else:
            nh.display.show_error("Empty pipe input")
        return

    # Wrapper mode
    if not cmd_args:
        nh.display.console.print("[yellow]Usage:[/yellow] hack <command> [args] OR <command> | hack")
        return

    tool = cmd_args[0]
    nh.display.show_step(f"Running wrapper for: {tool}")
    
    try:
        # Run the actual command and capture output
        process = subprocess.Popen(
            cmd_args,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1,
            universal_newlines=True
        )
        
        full_output = []
        for line in process.stdout:
            print(line, end="") # Real-time display
            full_output.append(line)
        
        process.wait()
        nh.process_output("".join(full_output), tool_hint=tool)
        
    except FileNotFoundError:
        nh.display.show_error(f"Tool not found: {tool}")
    except Exception as e:
        nh.display.show_error(f"Execution error: {str(e)}")

if __name__ == "__main__":
    main()
