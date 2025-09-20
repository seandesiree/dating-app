#!/bin/bash

echo "🌈 Queer Dating App Matching System Demo 🌈"
echo "=============================================="
echo ""

echo "This demo showcases a lean matching system that uses:"
echo "• Vector search with sentence transformers"
echo "• Queer-specific compatibility filtering"
echo "• Quality scoring to show only high-fit matches"
echo "• No ML training required - works immediately"
echo ""

echo "Choose your demo option:"
echo "1. Command line demo (shows matching results)"
echo "2. Web interface demo (interactive browser demo)"
echo "3. API demo (test the REST API)"
echo "4. All demos"
echo ""

read -p "Enter your choice (1-4): " choice

case $choice in
    1)
        echo "Running command line demo..."
        python demo.py
        ;;
    2)
        echo "Starting web demo server..."
        echo "Visit http://localhost:8001 in your browser"
        python web_demo.py
        ;;
    3)
        echo "Starting API server..."
        echo "In another terminal, run: python test_api.py"
        python api.py
        ;;
    4)
        echo "Running command line demo first..."
        python demo.py
        echo ""
        echo "Starting web demo server..."
        echo "Visit http://localhost:8001 in your browser"
        echo "Press Ctrl+C to stop the web demo"
        python web_demo.py
        ;;
    *)
        echo "Invalid choice. Please run the script again."
        ;;
esac
