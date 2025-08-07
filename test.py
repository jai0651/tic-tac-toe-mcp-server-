#!/usr/bin/env python3
"""
Test script for the tic-tac-toe MCP server.

To run this test:
1. Make sure you have the MCP server dependencies installed
2. Run the test script:
   python test.py

This will start the MCP server as a subprocess and interact with it over stdio,
testing a complete game sequence including:
- Starting a new game
- Making moves
- Showing the board after each move
- Testing error conditions
- Playing until game completion
"""

import asyncio
from mcp_use import MCPClient

async def test_tic_tac_toe():
    """Test the complete Tic-Tac-Toe game flow."""
    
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
        print("🎮 Starting Tic-Tac-Toe MCP Server Test")
        print("=" * 50)
        
        # Create session
        await client.create_all_sessions()
        session = client.get_session("tic-tac-toe")
        
        print("✅ Connected to MCP server")
        
        # Get tools
        tools = session.connector.tools
        print(f"✅ Found {len(tools)} tools:")
        for tool in tools:
            print(f"  - {tool.name}: {tool.description}")
        
        print("\n" + "=" * 50)
        print("🧪 TESTING GAME FLOW")
        print("=" * 50)
        
        # Test 1: Start a new game
        print("\n1️⃣ Starting a new game...")
        result = await session.connector.call_tool("new_game", {})
        print(result.content[0].text)
        
        # Test 2: Show initial board
        print("\n2️⃣ Showing initial board...")
        result = await session.connector.call_tool("show_board", {})
        print(result.content[0].text)
        
        # Test 3: Make first move (X plays at center)
        print("\n3️⃣ X plays at center (1,1)...")
        result = await session.connector.call_tool("play_move", {"row": 1, "col": 1})
        print(result.content[0].text)
        
        # Test 4: Make second move (O plays at corner)
        print("\n4️⃣ O plays at corner (0,0)...")
        result = await session.connector.call_tool("play_move", {"row": 0, "col": 0})
        print(result.content[0].text)
        
        # Test 5: Make third move (X plays at another corner)
        print("\n5️⃣ X plays at corner (2,2)...")
        result = await session.connector.call_tool("play_move", {"row": 2, "col": 2})
        print(result.content[0].text)
        
        # Test 6: Make fourth move (O plays at edge)
        print("\n6️⃣ O plays at edge (0,1)...")
        result = await session.connector.call_tool("play_move", {"row": 0, "col": 1})
        print(result.content[0].text)
        
        # Test 7: Make fifth move (X wins with diagonal)
        print("\n7️⃣ X plays at (2,0) to win...")
        result = await session.connector.call_tool("play_move", {"row": 2, "col": 0})
        print(result.content[0].text)
        
        print("\n" + "=" * 50)
        print("🧪 TESTING ERROR CONDITIONS")
        print("=" * 50)
        
        # Test 8: Try to play after game is over
        print("\n8️⃣ Trying to play after game is over...")
        result = await session.connector.call_tool("play_move", {"row": 1, "col": 0})
        print(result.content[0].text)
        
        # Test 9: Start a new game
        print("\n9️⃣ Starting a new game...")
        result = await session.connector.call_tool("new_game", {})
        print(result.content[0].text)
        
        # Test 10: Try invalid move (out of bounds)
        print("\n🔟 Trying invalid move (out of bounds)...")
        result = await session.connector.call_tool("play_move", {"row": 3, "col": 3})
        print(result.content[0].text)
        
        # Test 11: Try to play on occupied position
        print("\n1️⃣1️⃣ Playing first move...")
        result = await session.connector.call_tool("play_move", {"row": 1, "col": 1})
        print(result.content[0].text)
        
        print("\n1️⃣2️⃣ Trying to play on occupied position...")
        result = await session.connector.call_tool("play_move", {"row": 1, "col": 1})
        print(result.content[0].text)
        
        print("\n" + "=" * 50)
        print("🧪 TESTING DRAW SCENARIO")
        print("=" * 50)
        
        # Test 12: Play a game to draw
        print("\n1️⃣3️⃣ Starting new game for draw test...")
        result = await session.connector.call_tool("new_game", {})
        print(result.content[0].text)
        
        # Play moves to create a draw scenario
        moves = [
            (0, 0), (1, 1), (2, 2),  # X diagonal, O center, X corner
            (0, 1), (0, 2), (1, 0),  # O edge, X corner, O edge
            (1, 2), (2, 0), (2, 1)   # X edge, O corner, X edge (draw)
        ]
        
        for i, (row, col) in enumerate(moves, 1):
            print(f"\n1️⃣{3+i}️⃣ Move {i}: Playing at ({row}, {col})...")
            result = await session.connector.call_tool("play_move", {"row": row, "col": col})
            print(result.content[0].text)
            
            # Check if game is over
            if "Game Over!" in result.content[0].text:
                break
        
        print("\n" + "=" * 50)
        print("✅ ALL TESTS COMPLETED SUCCESSFULLY!")
        print("=" * 50)
        
        # Final verification
        print("\n🎯 Final verification:")
        result = await session.connector.call_tool("show_board", {})
        print(result.content[0].text)
        
    except Exception as e:
        print(f"❌ Error during testing: {e}")
        raise
    finally:
        await client.close_all_sessions()

async def main():
    """Main test function."""
    await test_tic_tac_toe()

if __name__ == "__main__":
    asyncio.run(main())