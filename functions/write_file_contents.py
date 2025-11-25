import os
from google.genai import types


def write_file(working_directory, file_path, content):
    working_directory = os.path.abspath(working_directory)
    full_path = os.path.join(working_directory, file_path)
    full_path = os.path.abspath(full_path)

    if not full_path.startswith(working_directory):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    try:

        if not os.path.exists(full_path):
            with open(full_path, "w") as f:
                f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error: {str(e)}"

schema_write_file = types.FunctionDeclaration(
    name = "write_file",
    description = "helps get the file contents and overwrite them",
    parameters = types.Schema(
        type = types.Type.OBJECT,
        properties = {
            "file_path":types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
            "content":types.Schema(
                type=types.Type.STRING,
                description="Helps write content in the file.",
            ),
        },
        required=["file_path", "content"],
    ),
)