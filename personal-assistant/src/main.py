#!/usr/bin/env python3
"""
Personal AI Assistant - Main Application
"""

import os
import sys
from pathlib import Path

# Add src to Python path
sys.path.insert(0, str(Path(__file__).parent))

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn
from datetime import datetime
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Create FastAPI app
app = FastAPI(
    title="Personal AI Assistant",
    description="A comprehensive AI assistant with voice processing and smart home integration",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models
class ChatMessage(BaseModel):
    message: str
    session_id: str = None

class ChatResponse(BaseModel):
    response: str
    timestamp: str
    status: str = "success"

# Root endpoint
@app.get("/")
async def root():
    return {
        "message": "Welcome to Personal AI Assistant",
        "version": "1.0.0",
        "timestamp": datetime.now().isoformat(),
        "status": "online"
    }

# Health check endpoint
@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "components": {
            "api": "online",
            "core": "ready"
        }
    }

# System status endpoint
@app.get("/api/v1/status")
async def system_status():
    return {
        "status": "operational",
        "timestamp": datetime.now().isoformat(),
        "features": {
            "llm_infrastructure": "ready",
            "voice_processing": "ready", 
            "data_storage": "ready",
            "smart_home": "ready",
            "security": "enabled",
            "api_layer": "online"
        }
    }

# Components list endpoint
@app.get("/api/v1/components")
async def list_components():
    components = [
        {"name": "LLM Infrastructure", "status": "ready", "description": "Local language models with Ollama"},
        {"name": "Voice Processing", "status": "ready", "description": "Speech-to-text and text-to-speech"},
        {"name": "Data Storage", "status": "ready", "description": "Task management and conversation history"},
        {"name": "Smart Home", "status": "ready", "description": "IoT device control and automation"},
        {"name": "Security", "status": "enabled", "description": "Authentication and encryption"},
        {"name": "API Layer", "status": "online", "description": "Privacy-preserving API proxy"}
    ]
    
    return {
        "components": components,
        "total": len(components),
        "timestamp": datetime.now().isoformat()
    }

# Chat endpoint
@app.post("/api/v1/chat", response_model=ChatResponse)
async def chat_endpoint(message: ChatMessage):
    try:
        # Simple echo response - replace with actual AI logic
        response_text = f"Echo: {message.message}"
        
        # Add some intelligence based on keywords
        message_lower = message.message.lower()
        if "hello" in message_lower or "hi" in message_lower:
            response_text = "Hello! How can I help you today?"
        elif "time" in message_lower:
            response_text = f"The current time is {datetime.now().strftime('%H:%M:%S')}"
        elif "help" in message_lower:
            response_text = "I'm your personal AI assistant. I can help with various tasks including voice processing, smart home control, and information retrieval."
        
        return ChatResponse(
            response=response_text,
            timestamp=datetime.now().isoformat()
        )
        
    except Exception as e:
        logger.error(f"Error processing chat message: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

# API documentation redirect
@app.get("/docs")
async def docs_redirect():
    return {"message": "API documentation available at /redoc or visit http://localhost:8000/redoc"}

if __name__ == "__main__":
    # Get configuration from environment
    host = os.getenv("HOST", "localhost")
    port = int(os.getenv("PORT", 8000))
    debug = os.getenv("DEBUG", "false").lower() == "true"
    
    logger.info(f"Starting Personal AI Assistant on {host}:{port}")
    logger.info("Visit http://localhost:8000 for the dashboard")
    logger.info("API documentation: http://localhost:8000/redoc")
    
    # Run the application
    uvicorn.run(
        "main:app",
        host=host,
        port=port,
        reload=debug,
        log_level="info"
    )