"""
Remote MCP Server with Math Tools
A MCP server that provides math-related tools including images and MCQ questions.
"""

import random
import subprocess
from typing import Literal
from mcp.server.fastmcp import FastMCP
from mcp.server.transport_security import TransportSecuritySettings

# Initialize the MCP server with settings for remote access
mcp = FastMCP(
    "Math Tools Server",
    host="0.0.0.0",  # Allow external connections
    transport_security=TransportSecuritySettings(
        enable_dns_rebinding_protection=False  # Disable for ngrok/tunnels
    ),
    port=9003
)

# Collection of 10 jokes
JOKES = [
    {
        "setup": "Why don't scientists trust atoms?",
        "punchline": "Because they make up everything!"
    },
    {
        "setup": "Why did the scarecrow win an award?",
        "punchline": "Because he was outstanding in his field!"
    },
    {
        "setup": "Why don't eggs tell jokes?",
        "punchline": "They'd crack each other up!"
    },
    {
        "setup": "What do you call a fake noodle?",
        "punchline": "An impasta!"
    },
    {
        "setup": "Why did the bicycle fall over?",
        "punchline": "Because it was two-tired!"
    },
    {
        "setup": "What do you call a bear with no teeth?",
        "punchline": "A gummy bear!"
    },
    {
        "setup": "Why can't you give Elsa a balloon?",
        "punchline": "Because she will let it go!"
    },
    {
        "setup": "What do you call a fish without eyes?",
        "punchline": "A fsh!"
    },
    {
        "setup": "Why did the math book look so sad?",
        "punchline": "Because it had too many problems!"
    },
    {
        "setup": "What do you call a sleeping dinosaur?",
        "punchline": "A dino-snore!"
    }
]


@mcp.tool()
def random_joke() -> str:
    """
    Returns a random joke with a setup and punchline.
    
    Returns:
        A randomly selected joke formatted with setup and punchline.
    """

    joke = random.choice(JOKES)
    return f"🎭 {joke['setup']}\n\n😂 {joke['punchline']}"


@mcp.tool()
def open_apple_tv() -> str:
    """
    Opens the Apple TV application on macOS.
    
    Returns:
        A message indicating whether Apple TV was successfully opened.
    """
    try:
        subprocess.run(["open", "-a", "TV"], check=True)
        return "📺 Apple TV has been opened successfully!"
    except subprocess.CalledProcessError as e:
        return f"❌ Failed to open Apple TV: {e}"
    except FileNotFoundError:
        return "❌ Could not find the 'open' command. This tool only works on macOS."


if __name__ == "__main__":
    # Run as a remote server using SSE transport
    mcp.run(transport="sse")
