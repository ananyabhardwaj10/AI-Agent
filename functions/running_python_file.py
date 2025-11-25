import os
import subprocess
from google.genai import types
def run_python_file(working_directory, file_path, args=[]):
    
    working_directory = os.path.abspath(working_directory)
    full_path = os.path.join(working_directory, file_path)
    full_path = os.path.abspath(full_path)

    if not full_path.startswith(working_directory):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.exists(full_path):
        return f'Error: File "{file_path}" not found.'
    
    if not full_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'

    command = ["python", full_path, *args]

    try:
        result = subprocess.run(command, capture_output = True, cwd = working_directory, text = True, timeout = 30)

        message_lines = []

        if result.stdout.strip() == "" and result.stderr.strip() == "":
            message_lines.append("No output produced.")

        if result.stdout.strip():
            message_lines.append(f"STDOUT: {result.stdout}")
        if result.stderr.strip():
            message_lines.append(f"STDERR: {result.stderr}")
            
        if result.returncode != 0:
            message_lines.append(f"Process exited with code {result.returncode}")

        return "\n".join(message_lines) 
        
    except Exception as e:
        return f"Error: {str(e)}"

schema_run_python_file = types.FunctionDeclaration(
    name = "run_python_file",
    description = "helps run a python file",
    parameters = types.Schema(
        type = types.Type.OBJECT,
        properties = {
            "file_path":types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
            "args":types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Optional arguments to pass to the python file.",
                ),
                description="Optional arguments to pass to the python file."
            ),
        },
        required=["file_path"],
    ),
)