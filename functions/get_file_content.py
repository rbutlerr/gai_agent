import os
from config import MAX_CHARS
from google.genai import types

def get_file_content(working_directory, file_path):
    try:
        wdir_path = os.path.abspath(working_directory)
        abs_file_path = os.path.normpath(os.path.join(wdir_path, file_path))
        valid_file_path = (os.path.commonpath([wdir_path, abs_file_path]) == wdir_path)
        if not valid_file_path:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(abs_file_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        with open(abs_file_path) as f:
            file_cont_str = f.read(MAX_CHARS)
            if f.read(1):
                file_cont_str += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            return file_cont_str
    except Exception as e:
        print(F"Error: {e}")
    

schema_get_file_content = types.FunctionDeclaration(
    name = "get_file_content",
    description = "Lists file contents from the specified file",
    parameters = types.Schema(
        type = types.Type.OBJECT,
        required=["file_path"],
        properties = {
            "file_path": types.Schema(
                type = types.Type.STRING,
                description = "relative path for the file from which to read content"
            ),
        },
    ),
)
