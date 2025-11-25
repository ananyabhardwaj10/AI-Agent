import os
from functions.config import MAX_CHARS
from google.genai import types

def get_file_content(working_directory, file_path):
    working_directory = os.path.abspath(working_directory)
    full_path = os.path.join(working_directory, file_path)
    full_path = os.path.abspath(full_path)

    # ADD THESE DEBUG LINES:
    #print(f"DEBUG - working_directory: {working_directory}")
    #print(f"DEBUG - file_path: {file_path}")
    #print(f"DEBUG - full_path: {full_path}")
    #print(f"DEBUG - os.path.isfile(full_path): {os.path.isfile(full_path)}")

    if not full_path.startswith(working_directory):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(full_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    try: 

        with open(full_path, "r") as f:
            file_content_string = f.read()

        if len(file_content_string) > MAX_CHARS:
            file_content_string = (file_content_string[:MAX_CHARS] + f'[...File "{file_path}" truncated at {MAX_CHARS} characters].')
        return file_content_string
    except Exception as e:
        return f"Error: {str(e)}"

schema_get_file_content = types.FunctionDeclaration(
    name = "get_file_content",
    description = "helps get the file contents and displays them",
    parameters = types.Schema(
        type = types.Type.OBJECT,
        properties = {
            "file_path":types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
        required=["file_path"],
    ),
)