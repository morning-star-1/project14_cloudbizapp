# Architecture

## Overview
- FastAPI app with in-memory storage
- Pydantic models validate requests

## Data flow
HTTP request -> FastAPI route -> in-memory store -> response

## Key decisions
- In-memory store for zero-setup demos
- Dockerfile for reproducible runs
