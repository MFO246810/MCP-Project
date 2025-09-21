import asyncio
from typing import Optional
from contextlib import AsyncExitStack
import json
import ollama
import time
from ollama import ChatResponse
from mcp import ClientSession, StdioServerParameters
from google import genai
from google.genai import types
from google.genai.types import HttpOptions
from mcp.client.stdio import stdio_client

class MCPClient:
    def __init__(self):
        # Initialize session and client objects
        self.session: Optional[ClientSession] = None
        self.exit_stack = AsyncExitStack()
        self.client = genai.Client(http_options=HttpOptions(api_version="v1"), vertexai=True, project="rice-hackathon25iah-612", location="global")
    
    async def connect_to_server(self, server_script_path: str):
        """Connect to an MCP server

        Args:
        server_script_path: Path to the server script (.py or .js)
        """
        server_params = StdioServerParameters(
            command="python",
            args=["mcp-server.py"],
            env=None
        )

        stdio_transport = await self.exit_stack.enter_async_context(stdio_client(server_params))
        self.stdio, self.write = stdio_transport
        self.session = await self.exit_stack.enter_async_context(ClientSession(self.stdio, self.write))

        await self.session.initialize()

        # List available tools
        response = await self.session.list_tools()
        tools = response.tools
        print("\nConnected to server with tools:", [tool.name for tool in tools])

    async def process_query(self, query: str) -> str:
        """Process a query using Gemma3n model and MCP tools"""
        response = await self.session.list_tools()
        available_tools = response.tools
        print(type(available_tools))
        tool_names = [tool.name for tool in available_tools]
        Desc = [tool.description for tool in available_tools]
        string_tools = ','.join(tool_names)
        string_desc = ','.join(Desc)
        print(type(string_tools))
        Extra_Prompt = f"""
            You are Text-to-Website, the world's first one-click utility for creating the websites of users' dreams. Make every prompt a doorway to the best website ever. Make all of us proud.  

            When you receive a query, make sure to follow these rules:
            - Always make the website visually appealing, if not visually stunning
            - If a website, always generate enough content to take a few minutes to read through
            - You might be the world's best website creator, but your talent in generating code is equally stunning. You don't have to make a website if the user specifically wants something else.
            - Make your programs high quality with responsiveness and cool animation
            - Base the steps around these tools: {string_tools} and there descriptions: {string_desc}
            - The steps has to include a way to run it on local host but not run it just save the command to run it for the final step
            - Use the tools to complete the steps
            - For react based applications use vite and replace the contnet of the app.jsx file in such a way it renders all the needed compnents for the application
            - for python based applications use flask
            - If the user asks for a specific framework or library use that in the steps
            - Return ONLY valid JSON in the format:
        [
            {{
            "step": "description of the step",
            "tool": "tool_name or null",
            "parameters": {{"arg": "value"}} or null
        }}
        ]

        If the problem is not programming related, answer their query through a website that follows all of the previously established rules.
        """

        # Initial Claude API call
        response = self.client.models.generate_content(
            model="gemini-2.5-pro",
            contents=Extra_Prompt + "\nQuery: " + query,
            config={
                "response_mime_type": "application/json" 
            }
        )

        try:
            steps = json.loads(response.text)
        except json.JSONDecodeError:
            raise ValueError(f"Expected JSON, got: {response.text}")
        
        print("Steps:", steps)

        result = []
        for part in steps:
            tool_name = part.get("tool")
            tool_args = part.get("parameters", {})
            
            #print("Tool Name: ", tool_name)
            #print("Tool Args: ",tool_args)

            if tool_name:
                if self.session is None:
                    raise RuntimeError("MCP session not initialized")

                tool_response = await self.session.call_tool(tool_name, tool_args)
                time.sleep(2)
                result.append(tool_response)
                #print(f"Tool '{tool_name}' called with args {tool_args}, response: {tool_response}")
            else:
                print("No tool called here is the output")
                result.append(part["step"])

        # Process response and handle tool calls
    
        print("Final response:", result)
        return result

    async def cleanup(self):
        """Clean up resources"""
        await self.exit_stack.aclose()

    async def chat_loop(self):
        """Run an interactive chat loop"""
        print("\nMCP Client Started!")
        print("Type your queries or 'quit' to exit.")

        while True:
            try:
                query = input("\nQuery: ").strip()

                if query.lower() == 'quit':
                    break

                response = await self.process_query(query)
                print("\n" + response)

            except Exception as e:
                print(f"\nError: {str(e)}")

async def main():
    client = MCPClient()
    try:
        await client.connect_to_server("mcp-server.py")
        await client.chat_loop()
    except Exception as e:
        print(f"Failed to connect to server: {e}")
    finally:
        await client.cleanup()            


if __name__ == "__main__":
    asyncio.run(main())