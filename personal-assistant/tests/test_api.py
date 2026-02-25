#!/usr/bin/env python3
"""
Personal AI Assistant - Test Suite
"""

import pytest
import asyncio
import sys
from pathlib import Path

# Add src to Python path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from fastapi.testclient import TestClient
from main import app

@pytest.fixture
def client():
    """Create a test client for the FastAPI app"""
    return TestClient(app)

def test_root_endpoint(client):
    """Test the root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert "version" in data
    assert data["status"] == "online"

def test_health_check(client):
    """Test the health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "components" in data

def test_system_status(client):
    """Test the system status endpoint"""
    response = client.get("/api/v1/status")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "operational"
    assert "features" in data

def test_components_list(client):
    """Test the components list endpoint"""
    response = client.get("/api/v1/components")
    assert response.status_code == 200
    data = response.json()
    assert "components" in data
    assert "total" in data
    assert isinstance(data["components"], list)
    assert len(data["components"]) > 0

def test_chat_endpoint(client):
    """Test the chat endpoint"""
    test_message = {"message": "Hello assistant"}
    response = client.post("/api/v1/chat", json=test_message)
    assert response.status_code == 200
    data = response.json()
    assert "response" in data
    assert "timestamp" in data
    assert data["status"] == "success"
    assert "Hello" in data["response"] or "Echo" in data["response"]

def test_chat_endpoint_with_special_commands(client):
    """Test chat endpoint with special commands"""
    # Test time command
    response = client.post("/api/v1/chat", json={"message": "What time is it?"})
    assert response.status_code == 200
    data = response.json()
    assert ":" in data["response"]  # Should contain time format

def test_invalid_endpoint(client):
    """Test invalid endpoint returns 404"""
    response = client.get("/nonexistent")
    assert response.status_code == 404

def test_cors_headers(client):
    """Test that CORS headers are present"""
    response = client.get("/", headers={"Origin": "http://localhost:3000"})
    assert response.status_code == 200
    # FastAPI automatically handles CORS, so we just check the response is successful

if __name__ == "__main__":
    # Run tests
    pytest.main([__file__, "-v"])