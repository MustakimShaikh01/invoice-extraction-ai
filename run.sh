#!/bin/bash
# Run the FastAPI app locally (assumes virtualenv activated and dependencies installed)
export UPLOAD_DIR=./data/uploads
mkdir -p $UPLOAD_DIR
echo "Starting uvicorn on http://127.0.0.1:8000 ..."
uvicorn src.api.main:app --reload --port 8000