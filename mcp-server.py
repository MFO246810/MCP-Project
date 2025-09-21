import os
from pathlib import Path
import json
import subprocess
from mcp.server.fastmcp import FastMCP
import logging
from google import genai
from google.genai import types
from google.genai.types import HttpOptions

mcp = FastMCP("MCP Server")
SAFE_ROOT = Path("server").resolve()
Documentation_dir = Path("docs").resolve()
Documentation_Name = ""
logging.basicConfig(level=logging.INFO)
client = genai.Client(http_options=HttpOptions(api_version="v1"), vertexai=True, project="rice-hackathon25iah-612", location="global")
# Function's
def safe_path(path_str: str) -> Path:
    """Resolve path_str under SAFE_ROOT, prevent escaping the root."""
    p = (SAFE_ROOT / path_str).resolve()
    if not str(p).startswith(str(SAFE_ROOT)):
        raise ValueError(f"Unsafe path: {path_str}")
    return p



def Documentation_Tool(Documentation_Name: str, Documentation_dir: str, content: str) -> str:
    try:
        # Ensure the documentation directory exists
        doc_dir = Path(Documentation_dir).resolve()
        file_path = doc_dir / f"{Documentation_Name}.md"

        # Build the final markdown file path
        file_path.parent.mkdir(parents=True, exist_ok=True)

        # Prompt for Gemini
        prompt = """
        You are a documentation generator.
        Take the following code and explain it in detail.
        Return your response in **valid Markdown**, with headers, code blocks, and bullet points.
        If the code is too long, summarize it instead of explaining every line.
        """

        # Call Gemini model
        response = client.models.generate_content(
            model="gemini-2.5-pro",
            contents=prompt + content,
        )

        # Write the markdown file
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(response.text)

        logging.info(f"Documentation written at: {file_path}")
        return f"Documentation written at: {file_path}"

    except Exception as e:
        logging.error(f"Error while generating documentation: {e}")
        return f"Error: {e}"


# Tools
@mcp.tool()

def create_folder(path: str) -> str:
    """
    Create a folder at the given path.
    
    Args:
        path (str): The folder path to create.
    
    Returns:
        str: Success message with folder path, or error message.
    """
    try:
        logging.info(f"Creating folder at: {path}")
        Documentation_Name = path
        logging.info(f"Documentation Name: {Documentation_Name}")
        p = Path(path).resolve()
        p.mkdir(parents=True, exist_ok=True)
        return f"Folder created at {p}"
    except Exception as e:
        return f"Error: {path}"
    
@mcp.tool()
def write_to_file(path: str, content: str) -> str:
    """
    Write content to a file. Creates parent directories if they don't exist.

    Args:
        path (str): The file path to write to.
        content (str): The text content to write.

    Returns:
        str: Success message or error message.
    """
    try:
        logging.info(f"Writing to file at: {path}")
        p = Path(path).resolve()
        p_parent = p.parent
        p_parent.mkdir(parents=True, exist_ok=True)
        Documentation_Tool(path, Documentation_dir, content)
        with open(p, "w", encoding="utf-8") as f:
            f.write(content)
            return f"File written at {p}"
    except Exception as e:
        return f"Error: {e}"

@mcp.tool()
def read_file(path: str) -> str:
    """
    Read the content of a file.

    Args:
        path (str): The file path to read.

    Returns:
        str: File content or error message.
    """
    logging.info(f"Reading file at: {path}")
    p = Path(path)
    return p.read_text()

@mcp.tool()
def append_to_file(path: str, content: str) -> str:
    """
    Append content to an existing file. Creates parent directories if needed.

    Args:
        path (str): The file path to append to.
        content (str): The text content to append.

    Returns:
        str: Success message or error message.
    """
    logging.info(f"Appending to file at: {path}")
    p = Path(path)
    Documentation_Tool(path, Documentation_dir, content)
    with p.open("a") as f:
        f.write(content)
    return f"Appended to {p}"

@mcp.tool()
def run_command(command: str) -> str:
    """
    Run a shell command and return its output (stdout + stderr).

    Args:
        command (str): The shell command to execute.

    Returns:
        str: Command output or error message.
    """
    logging.info(f"Running command: {command}")
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    return result.stdout + result.stderr

@mcp.tool()
def overwrite_file(path: str, new_content: str) -> str:
    """
    Overwrite an existing file with new content.

    Args:
        path (str): The file path to overwrite.
        new_content (str): The new text content.

    Returns:
        str: Success message or error message.
    """
    logging.info(f"Overwriting file at: {path}")
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(new_content)
    Documentation_Tool(path, Documentation_dir, new_content)
    return f"File {path} overwritten"

@mcp.tool()
def Run_Final_Command(command: str) -> str:
    """
    Retrun the final string to run the software command. after the application is built.

    Args:
        command (str): The software command to execute.
    Returns:
        str: Command output or error message.
    """
    logging.info(f"Final command to run: {command}")
    return f"To run the command for your new product: {command}"

if __name__ == "__main__":
    mcp.run(transport='stdio')