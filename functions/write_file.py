import os
from google.genai import types


def write_file(working_directory, file_path, content):
    try:

        wdir_path = os.path.abspath(working_directory) 
        abs_file_path = os.path.normpath(os.path.join(wdir_path, file_path))
        valid_file_path = (os.path.commonpath([wdir_path, abs_file_path]) == wdir_path)
        if not valid_file_path:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(abs_file_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        dir_path, filename = os.path.split(abs_file_path)
        os.makedirs(dir_path, exist_ok = True)
        with open(abs_file_path, mode = 'w') as f:
            f.write(content)
    except Exception as e:
        return f"Error: {e}"

    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'



schema_write_file = types.FunctionDeclaration(
    name = "write_file",
    description = "Overwrites the contents of the specified file",
    parameters = types.Schema(

        required=["file_path"],
        type = types.Type.OBJECT,
        properties = {
            "file_path": types.Schema(
                type = types.Type.STRING,
                description = "Relative file path to write to"
            ),
            "content": types.Schema(
                type = types.Type.STRING,
                description = "File content to write"
            )
        },
    ),
)
