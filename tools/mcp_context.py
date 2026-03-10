# Model Context Protocol (MCP) - Shared Context for Multi-Agent Communication
# Provides efficient memory sharing between agents to reduce token usage

class MCPContext:
    """
    MCP (Model Context Protocol) implementation for shared context between agents.
    Acts as a centralized memory store that allows agents to share data efficiently
    without redundant token passing.
    """

    def __init__(self):
        self.shared_context = {}

    def update(self, key: str, value: str):
        """Store or update a context entry and log the update."""
        self.shared_context[key] = value
        print(f"✅ MCP updated: {key}")

    def get(self, key: str):
        """Retrieve a context entry by key. Returns default message if not found."""
        return self.shared_context.get(key, "No context yet")

    def get_all(self):
        """Retrieve all stored context entries."""
        return self.shared_context

    def clear(self):
        """Clear all stored context."""
        self.shared_context = {}
        print("🗑️ MCP context cleared")


# Module-level singleton instance for shared access across agents
mcp = MCPContext()
