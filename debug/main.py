# |------------------------------------------------------------------------------------------------------------------|
# | main.py is generated for debugging only.                                                                        |
# |------------------------------------------------------------------------------------------------------------------|
import asyncio
import logging
import os
import sys
import logging
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from server import mcp
import handler

# Configure logging to output to stdout (standard output)
# This setup ensures that all log messages at the INFO level and above are displayed
logging.basicConfig(
    stream=sys.stdout,                   # Direct log output to standard output
    level=logging.INFO,                  # Set the logging level to INFO
    format='%(levelname)s: %(message)s' # Define the format of log messages
)

# Set default transport if it doesn't exist
transport = getattr(handler, 'transport', 'http')


async def main():
    logging.info('Start MCP Server ...')

    # FastMCP handles the server setup automatically
    # Just run the FastMCP instance from the handler
    await mcp.run_async(
        transport=transport,
        host="0.0.0.0",
        port=5000,
        log_level="DEBUG",
        path="/"
    )


if __name__ == "__main__":
    asyncio.run(main())