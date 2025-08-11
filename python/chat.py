"""Simple command line to test MCP server implementation.

ANTHROPIC_API_KEY=<key> python chat.py

Expand this to test your agent MCP implementation. Extend it to manage
a command line conversation with the user.
"""

import asyncio
import os
import logging
from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic
from mcp_use import MCPAgent, MCPClient

# Configure logging to write to file instead of terminal
log_dir = "logs"
if not os.path.exists(log_dir):
    os.makedirs(log_dir)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(os.path.join(log_dir, 'game.log')),
        logging.StreamHandler()  # Add console handler back
    ]
)

# Set all external library loggers to WARNING or higher to suppress their console output
logging.getLogger("mcp_use").setLevel(logging.WARNING)
logging.getLogger("langchain").setLevel(logging.WARNING)
logging.getLogger("anthropic").setLevel(logging.WARNING)
logging.getLogger("httpx").setLevel(logging.WARNING)
logging.getLogger("urllib3").setLevel(logging.WARNING)
logging.getLogger("asyncio").setLevel(logging.WARNING)
logging.getLogger("fastmcp").setLevel(logging.WARNING)  # Add this line
logging.getLogger("mcp").setLevel(logging.WARNING)      # Add this line

async def play_tic_tac_toe():
    """Play Tic-Tac-Toe against the LLM."""
    
    # Load environment variables
    load_dotenv()
    
    # Check for API key
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        print("❌ Error: ANTHROPIC_API_KEY environment variable not set")
        print("Please set your Anthropic API key:")
        print("export ANTHROPIC_API_KEY=your_api_key_here")
        return
    
    # Configure MCP client
    config = {
        "mcpServers": {
            "tic-tac-toe": {
                "command": "python",
                "args": ["main.py"]
            }
        }
    }
    
    client = MCPClient(config=config)
    llm = ChatAnthropic(model="claude-3-5-haiku-20241022")
    
    # Create agent with specific system prompt for Tic-Tac-Toe
    system_prompt = """You are playing Tic-Tac-Toe against a human player. You are 'O' and the human is 'X'.

Game Rules:
- The board is 3x3 with positions labeled (row, col) where both row and col are 0-2
- You play as 'O', the human plays as 'X'
- Take turns making moves until someone wins or it's a draw
- You can only make one move per turn

Available Tools:
- new_game: Start a new game
- show_board: Display the current board state
- play_move: Make a move at specified position (requires row and col parameters 0-2)

Instructions:
1. Always start by calling new_game to begin
2. After each move, call show_board to see the current state
3. When it's your turn, analyze the board and make the best strategic move using play_move
4. Be helpful and explain your moves briefly
5. If the game is over, congratulate the winner or acknowledge the draw

Remember: You are 'O' and the human is 'X'. Make strategic moves to win!"""

    agent = MCPAgent(
        llm=llm, 
        client=client, 
        max_steps=50,
        system_prompt=system_prompt
    )
    
    print("🎮 Welcome to Tic-Tac-Toe vs AI!")
    print("You are 'X', the AI is 'O'")
    print("=" * 40)
    
    try:
        # Start the game
        print("🤖 AI is starting a new game...")
        
        # Initialize the game without streaming verbose output
        result = await agent.run("Start a new Tic-Tac-Toe game and show me the board.")
        print(result)
        
        print("\n" + "=" * 40)
        print("🎯 Your turn! Enter your move as 'row col' (e.g., '1 1' for center)")
        print("Type 'quit' to exit, 'board' to see current state")
        print("=" * 40)
        
        # Game loop
        while True:
            try:
                # Get user input
                user_input = input("\nYour move (row col): ").strip().lower()
                
                if user_input == 'quit':
                    print("👋 Thanks for playing!")
                    break
                elif user_input == 'board':
                    # Show current board without streaming verbose output
                    result = await agent.run("Show me the current board state.")
                    print(result)
                    continue
                
                # Parse user move
                try:
                    row, col = map(int, user_input.split())
                    if not (0 <= row <= 2 and 0 <= col <= 2):
                        print("❌ Invalid position. Row and column must be 0-2.")
                        continue
                except ValueError:
                    print("❌ Invalid format. Please enter 'row col' (e.g., '1 1')")
                    continue
                
                # Make user's move (X) - directly through MCP server
                print(f"🎯 You played at ({row}, {col})")
                
                # Make the human's move directly through the MCP server
                session = client.get_session("tic-tac-toe")
                result = await session.connector.call_tool("play_move", {"row": row, "col": col})
                move_result = result.content[0].text
                print(move_result)
                
                # Check if the move was invalid
                if move_result.startswith("Error:"):
                    print("❌ Invalid move! Please try again.")
                    continue
                
                # Check if game is over after human's move
                board_result = await session.connector.call_tool("show_board", {})
                board_text = board_result.content[0].text
                print(board_text)
                
                # Check if game ended after human's move
                if "wins!" in board_text or "It's a draw!" in board_text:
                    print("\n🎉 Game Over!")
                    play_again = input("Would you like to play again? (y/n): ").strip().lower()
                    if play_again in ['y', 'yes']:
                        print("\n🤖 Starting a new game...")
                        result = await agent.run("Start a new Tic-Tac-Toe game and show me the board.")
                        print(result)
                        print("\n" + "=" * 40)
                        print("🎯 Your turn! Enter your move as 'row col' (e.g., '1 1' for center)")
                        print("Type 'quit' to exit, 'board' to see current state")
                        print("=" * 40)
                    else:
                        print("👋 Thanks for playing!")
                        break
                    continue
                
                # AI's turn - ask AI to make its move (O)
                print("\n🤖 AI is thinking...")
                result = await agent.run("Now it's my turn as O. Analyze the board and make the best strategic move for me.")
                print(result)
                
                # Check if game is over after AI's move
                board_result = await session.connector.call_tool("show_board", {})
                board_text = board_result.content[0].text
                print(board_text)
                
                # Check if game ended after AI's move
                if "wins!" in board_text or "It's a draw!" in board_text:
                    print("\n🎉 Game Over!")
                    play_again = input("Would you like to play again? (y/n): ").strip().lower()
                    if play_again in ['y', 'yes']:
                        print("\n🤖 Starting a new game...")
                        result = await agent.run("Start a new Tic-Tac-Toe game and show me the board.")
                        print(result)
                        print("\n" + "=" * 40)
                        print("🎯 Your turn! Enter your move as 'row col' (e.g., '1 1' for center)")
                        print("Type 'quit' to exit, 'board' to see current state")
                        print("=" * 40)
                    else:
                        print("👋 Thanks for playing!")
                        break
                    continue
                
            except KeyboardInterrupt:
                print("\n👋 Game interrupted. Thanks for playing!")
                break
            except Exception as e:
                print(f"❌ Error: {e}")
                continue
    
    except Exception as e:
        print(f"❌ Error during game: {e}")
    finally:
        await client.close_all_sessions()

async def main():
    """Main function."""
    await play_tic_tac_toe()

if __name__ == "__main__":
    asyncio.run(main())