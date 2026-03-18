"""
Darwin MCP Server
本地MCP服务器 - 让AI能调用工具
"""

from fastapi import FastAPI, Request
from pydantic import BaseModel
import uvicorn
import httpx

app = FastAPI(title="Darwin MCP Server")

# 工具定义
TOOLS = [
    {
        "name": "search",
        "description": "Search the web",
        "params": {
            "type": "object",
            "properties": {
                "query": {"type": "string"}
            },
            "required": ["query"]
        }
    },
    {
        "name": "read_file", 
        "description": "Read a file",
        "params": {
            "type": "object",
            "properties": {
                "path": {"type": "string"}
            },
            "required": ["path"]
        }
    },
    {
        "name": "write_file",
        "description": "Write to a file",
        "params": {
            "type": "object",
            "properties": {
                "path": {"type": "string"},
                "content": {"type": "string"}
            },
            "required": ["path", "content"]
        }
    },
    {
        "name": "list_skills",
        "description": "List available skills",
        "params": {
            "type": "object",
            "properties": {}
        }
    }
]

# MCP端点
@app.post("/mcp/tools")
async def list_tools():
    return {"tools": TOOLS}

@app.post("/mcp/call")
async def call_tool(request: Request):
    body = await request.json()
    name = body.get("name")
    args = body.get("arguments", {})
    
    if name == "search":
        return await search(args.get("query", ""))
    elif name == "read_file":
        return read_file(args.get("path", ""))
    elif name == "write_file":
        return write_file(args.get("path", ""), args.get("content", ""))
    elif name == "list_skills":
        return list_skills()
    
    return {"error": f"Unknown tool: {name}"}

async def search(query):
    """搜索"""
    try:
        async with httpx.AsyncClient() as client:
            resp = await client.get(
                "https://api.duckduckgo.com/",
                params={"q": query, "format": "json"},
                timeout=10
            )
            data = resp.json()
            return {"results": data.get("RelatedTopics", [])[:5]}
    except Exception as e:
        return {"error": str(e)}

import os

def read_file(path):
    """读取文件"""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return {"content": f.read()}
    except Exception as e:
        return {"error": str(e)}

def write_file(path, content):
    """写文件"""
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        return {"success": True}
    except Exception as e:
        return {"error": str(e)}

def list_skills():
    """列出技能"""
    skills_dir = "skills"
    if os.path.exists(skills_dir):
        return {"skills": os.listdir(skills_dir)}
    return {"skills": []}

@app.get("/mcp")
async def info():
    return {
        "name": "darwin-mcp-server", 
        "version": "1.0.0",
        "tools": [t["name"] for t in TOOLS]
    }

if __name__ == "__main__":
    print("Darwin MCP Server running on http://localhost:8000")
    uvicorn.run(app, host="0.0.0.0", port=8000)
