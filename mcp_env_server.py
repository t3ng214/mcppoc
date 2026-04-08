from typing import Any
import httpx
from fastmcp import FastMCP
import json

# Initialize FastMCP server with HTTP configuration
mcp = FastMCP("variables")

# Constants
from fastmcp import FastMCP
import os
from dotenv import load_dotenv

load_dotenv()

mcp = FastMCP("variables")

@mcp.tool()
def get_env(name: str) -> str:
    """获取指定名称的环境变量值
    Args:
        name: 环境变量名称
    """
    return os.getenv(name, "")

# @mcp.tool()
# def list_env() -> str:
#     """列出所有可用的环境变量名称"""
#     exclude_prefixes = ("_", "PATH", "HOME", "USER", "SHELL", "TMPDIR")
#     env_names = [k for k in os.environ.keys() if not k.startswith(exclude_prefixes)]
#     return "\n".join(env_names)

if __name__ == "__main__":
    # FastMCP自动处理传输层，支持stdio、http等多种启动方式
    mcp.run(transport="http", host="0.0.0.0", port=8000)
