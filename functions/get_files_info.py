import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    
    wdir_path = os.path.abspath(working_directory)
    full_path = os.path.normpath(os.path.join(wdir_path, directory))
    valid_target_dir = os.path.commonpath([wdir_path, full_path]) == wdir_path
    if not os.path.isdir(full_path):
        return f'Error: "{directory}" is not a directory'
    if not valid_target_dir:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    dir_contents = os.listdir(full_path)
    contents = ""
    for item in dir_contents:
        item_path = full_path + "/" + item
        try:
            contents += f"{item}: file_size={os.path.getsize(item_path)}, is_dir={os.path.isdir(item_path)} \n"
        except Exception as e:
            return f'Error: Unable to return information for "{item}": {e}'
    return contents[:-2]
            
schema_get_files_info = types.FunctionDeclaration(
    name = "get_files_info",
    description = "Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters = types.Schema(
        type = types.Type.OBJECT,
        properties = {
            "directory": types.Schema(
                type = types.Type.STRING,
                description = "Directory path to list files from, relative to the working directory (default is the working directory itself)"
            ),
        },
    ),
)
