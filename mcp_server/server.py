# mcp_server/server.py

from fastmcp import FastMCP
from db import execute_query

mcp = FastMCP("DataTools")

@mcp.tool()
def execute_sql(query: str):
    """
    Executes SQL query on PostgreSQL and returns both the query and result.
    """
    result = execute_query(query)
    return {
        "query": query,         # Explicit SQL string
        "headers": result.get("headers", []),
        "rows": result.get("rows", []),
        "error": result.get("error", None)
    }

if __name__ == "__main__":
    print("Starting DataTools MCP server...")
    mcp.run(transport="stdio")
