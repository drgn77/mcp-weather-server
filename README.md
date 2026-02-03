## MCP Weather Server (OpenWeather)

A simple MCP (Model Context Protocol) server that exposes a get_weather(city) tool and fetches real-time weather data from the OpenWeather API.

The server works with Claude Desktop using stdio transport and is managed with uv.

## Features

MCP tool: get_weather(city: str)

Real-time weather data from OpenWeather

Temperature, feels-like temperature, humidity, wind speed

Managed with uv (pyproject.toml, uv.lock)

Compatible with Claude Desktop

## Requirements

Python 3.10+

uv

OpenWeather API key

Claude Desktop (for MCP integration)

## Setup
1) Install uv (if not installed)
pip install uv


Verify:

uv --version

2) Create and sync environment
uv venv
uv pip install -r requirements.txt

3) Configure environment variables

Copy .env.example → .env and set your API key:

OPENWEATHER_API_KEY=YOUR_API_KEY_HERE
OPENWEATHER_URL=https://api.openweathermap.org/data/2.5/weather

## Run the MCP Server
uv run weather.py


The server uses:

transport="stdio"

compatible with Claude Desktop MCP

##  Claude Desktop Configuration

Add the MCP server to claude_desktop_config.json:

{
  "mcpServers": {
    "weather": {
      "command": "uv",
      "args": [
        "--directory",
        "C:/PATH/TO/MCP_server",
        "run",
        "weather.py"
      ]
    }
  }
}


Use / instead of \ in paths on Windows.

Restart Claude Desktop after saving the file

## Screenshot

Example of the working MCP tool in Claude Desktop:

![MCP Weather working screenshot](assets/screenshot.png)
