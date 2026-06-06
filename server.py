from mcp_app import mcp

import tools.arxiv_tool
import tools.wikipedia_tool
import prompts.review
import resources.notes

import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

logger.info("Server starting...")

if __name__ == "__main__":
    mcp.run(
        transport="streamable-http",
    )