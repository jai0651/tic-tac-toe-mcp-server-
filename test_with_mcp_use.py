#!/usr/bin/env python3
"""
Test the MCP server using mcp-use client.
"""

import asyncio
from mcp_use import MCPClient

async def test_mcp_server():
    """Test the MCP server using mcp-use."""
    
    # Configuration for our server
    config = {
        "mcpServers": {
            "tic-tac-toe": {
                "command": "python",
                "args": ["main.py"]
            }
        }
    }
    
    client = MCPClient(config=config)
    
    try:
        # Create session
        await client.create_all_sessions()
        session = client.get_session("tic-tac-toe")
        
        print("✅ Connected to MCP server")
        
        # Get tools
        tools = session.connector.tools
        print(f"✅ Found {len(tools)} tools:")
        for tool in tools:
            print(f"  - {tool.name}: {tool.description}")
        
        # Test new_game
        print("\n🧪 Testing new_game...")
        result = await session.connector.call_tool("new_game", {})
        print(f"Result: {result.content[0].text}")
        
        # Test show_board
        print("\n🧪 Testing show_board...")
        result = await session.connector.call_tool("show_board", {})
        print(f"Result: {result.content[0].text}")
        
        # Test play_move
        print("\n🧪 Testing play_move...")
        result = await session.connector.call_tool("play_move", {"row": 1, "col": 1})
        print(f"Result: {result.content[0].text}")
        
        # Test another move
        print("\n🧪 Testing another move...")
        result = await session.connector.call_tool("play_move", {"row": 0, "col": 0})
        print(f"Result: {result.content[0].text}")
        
    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        await client.close_all_sessions()

if __name__ == "__main__":
    asyncio.run(test_mcp_server()) 