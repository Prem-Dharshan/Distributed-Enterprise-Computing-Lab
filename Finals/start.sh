#!/bin/bash
echo "Starting Auth Service..."
python -m auth_service.app.main &

echo "Starting Library Service..."
python -m library_service.app.main