#!/bin/bash
cd /Users/alex/dev/wmonkey
echo "Starting Trading Signal System Web Interface..."
echo "================================================"
echo ""
echo "Server will be available at: http://localhost:8000"
echo ""
echo "Pages:"
echo "  - Home:              http://localhost:8000/"
echo "  - Strategies:        http://localhost:8000/strategies/view"
echo "  - Backtest Results:  http://localhost:8000/backtests/view"
echo ""
echo "Press CTRL+C to stop the server"
echo "================================================"
echo ""

python3 -m uvicorn web.backend.src.api:app --host 0.0.0.0 --port 8077
