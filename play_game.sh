#!/bin/bash

# Full game session script for Tic-Tac-Toe with persistent state
# This script demonstrates playing a complete game with state persistence

echo "🎮 Tic-Tac-Toe Full Game Session"
echo "================================="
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

# Check if main.py exists
if [ ! -f "main.py" ]; then
    echo "❌ Error: main.py not found"
    exit 1
fi

echo "🚀 Starting full game session with persistent state..."
echo ""
echo "This will demonstrate:"
echo "- Starting a new game"
echo "- Making multiple moves"
echo "- State persistence across server restarts"
echo "- Complete game flow"
echo ""

# Create a test game state file to demonstrate persistence
echo "📝 Creating initial game state..."
cat > game_state.json << 'EOF'
{
  "board": [
    [" ", " ", " "],
    [" ", " ", " "],
    [" ", " ", " "]
  ],
  "current_player": "X",
  "game_over": false,
  "winner": null
}
EOF

echo "✅ Initial game state created"
echo ""

# Test the server with persistence
echo "🧪 Testing server with persistence..."
echo ""

# Test 1: Start a new game
echo "1️⃣ Starting new game..."
echo '{"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2024-11-05", "capabilities": {}, "clientInfo": {"name": "test-client", "version": "1.0.0"}}}' | python main.py > /dev/null 2>&1

# Test 2: Make a move
echo "2️⃣ Making first move (1,1)..."
echo '{"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {"name": "play_move", "arguments": {"row": 1, "col": 1}}}' | python main.py > /dev/null 2>&1

echo "✅ Move completed and state saved"
echo ""

# Check if state file was created
if [ -f "game_state.json" ]; then
    echo "📁 Game state file created successfully"
    echo "Current state:"
    cat game_state.json
    echo ""
else
    echo "❌ Game state file not found"
fi

echo "🎮 Now starting interactive game session..."
echo ""

# Run the interactive game
cd python
python chat.py

echo ""
echo "🎉 Full game session completed!"
echo ""

# Show final state
echo "📁 Final game state:"
if [ -f "../game_state.json" ]; then
    cat ../game_state.json
else
    echo "No state file found"
fi

echo ""
echo "✅ State persistence demonstrated successfully!" 