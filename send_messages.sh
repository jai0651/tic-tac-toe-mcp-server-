#!/bin/bash

# Example script for sending messages to the Tic-Tac-Toe LLM agent
# This demonstrates how to interact with the AI player

echo "🎮 Tic-Tac-Toe LLM Interaction Example"
echo "======================================"
echo ""

# Check if API key is set
if [ -z "$ANTHROPIC_API_KEY" ]; then
    echo "❌ Error: ANTHROPIC_API_KEY environment variable not set"
    echo "Please set your Anthropic API key:"
    echo "export ANTHROPIC_API_KEY=your_api_key_here"
    exit 1
fi

echo "✅ API key is set"
echo ""

# Check if chat.py exists
if [ ! -f "python/chat.py" ]; then
    echo "❌ Error: python/chat.py not found"
    exit 1
fi

echo "🚀 Starting Tic-Tac-Toe game with AI..."
echo ""
echo "Instructions:"
echo "- You are 'X', the AI is 'O'"
echo "- Enter moves as 'row col' (e.g., '1 1' for center)"
echo "- Type 'quit' to exit, 'board' to see current state"
echo "- The AI will respond to your moves"
echo ""

# Run the chat script
cd python
python chat.py

echo ""
echo "🎉 Game session completed!" 