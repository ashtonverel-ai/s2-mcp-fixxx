from fastmcp import FastMCP
from fastmcp.server.proxy import ProxyClient

app = FastMCP("MCP Gabungan")

s2_proxy = FastMCP.as_proxy(
    ProxyClient("https://s2-mcp-fix-ad62ab.apps.deployvera.com/mcp")
)
app.mount(s2_proxy)

if __name__ == "__main__":
    app.run(transport="http", host="0.0.0.0", port=10000)
