from mcp.server import MCPServer
import psutil

mcp = MCPServer("PC Monitor", "1.0.0")

@mcp.tool()
def get_memory() -> dict:
    """Get PC memory usage."""
    mem = psutil.virtual_memory()

    return {
        "total_gb": round(mem.total / 1024**3, 2),
        "used_gb": round(mem.used / 1024**3, 2),
        "percent": mem.percent
    }

@mcp.tool()
def get_cpu() -> float:
    """Get CPU usage percentage."""

    return psutil.cpu_percent(interval=1)

@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers."""

    return a + b

if __name__ == "__main__":
    mcp.run(transport="stdio")
