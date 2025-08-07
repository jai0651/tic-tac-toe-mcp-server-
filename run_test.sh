#!/bin/bash

# Test script for the Tic-Tac-Toe MCP server
# This script runs the comprehensive test suite

echo "🎮 Tic-Tac-Toe MCP Server Test Suite"
echo "======================================"
echo ""

# Check if Python is available
if ! command -v python &> /dev/null; then
    echo "❌ Error: Python is not installed or not in PATH"
    exit 1
fi

# Check if main.py exists
if [ ! -f "main.py" ]; then
    echo "❌ Error: main.py not found"
    exit 1
fi

# Check if test.py exists
if [ ! -f "test.py" ]; then
    echo "❌ Error: test.py not found"
    exit 1
fi

echo "✅ Environment check passed"
echo ""

# Run the test
echo "🧪 Running comprehensive test suite..."
echo ""

python test.py

# Check exit code
if [ $? -eq 0 ]; then
    echo ""
    echo "✅ All tests passed successfully!"
    echo "🎉 The MCP server is working correctly."
else
    echo ""
    echo "❌ Some tests failed. Please check the output above."
    exit 1
fi 