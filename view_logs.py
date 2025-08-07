#!/usr/bin/env python3
"""Simple script to view game logs."""

import os
import sys

def view_logs():
    """View the game logs."""
    log_file = "logs/game.log"
    
    if not os.path.exists(log_file):
        print("❌ No log file found. Run the game first to generate logs.")
        return
    
    print("📋 Game Logs:")
    print("=" * 50)
    
    try:
        with open(log_file, 'r') as f:
            content = f.read()
            if content.strip():
                print(content)
            else:
                print("Log file is empty.")
    except Exception as e:
        print(f"❌ Error reading log file: {e}")

if __name__ == "__main__":
    view_logs() 