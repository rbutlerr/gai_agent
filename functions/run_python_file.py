import os, subprocess
from google.genai import types


def run_python_file(working_directory, file_path, args=None):
    try:
        wdir_path = os.path.abspath(working_directory)
        abs_file_path = os.path.normpath(os.path.join(wdir_path, file_path))
        valid_file_path = os.path.commonpath([wdir_path, abs_file_path]) == wdir_path
        if not valid_file_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(abs_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if file_path[-3:] != ".py":
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", abs_file_path]
        if args:
            command.extend(args)

        subprocess_return = subprocess.run(command, text=True, timeout = 30,
                                           capture_output = True)
        subprocess_str = ""
        if subprocess_return.returncode:
            subprocess_str += f"Process exited with code {subprocess_return.returncode}"
        if (not subprocess_return.stdout) and (not subprocess_return.stderr):
            subprocess_str += "No output produced"
        else:
            subprocess_str += f"STDOUT: {subprocess_return.stdout} \nSTDERR: {subprocess_return.stderr}"
        return subprocess_str
    except Exception as e:
        return f"Error: executing Python file: {e}"


schema_run_python_file = types.FunctionDeclaration(
    name = "run_python_file",
    description = "executes the specified python file",
    parameters = types.Schema(
        type = types.Type.OBJECT,
        required = ["file_path"],
        properties = {
            "file_path": types.Schema(
                type = types.Type.STRING,
                description = "File path of file to run, relative to the working directory"
            ),
            "args": types.Schema(
                type = types.Type.ARRAY,
                items = types.Schema(
                    type = types.Type.STRING
                ),
                description = "Optional arguments to include with the python run command"
            ),
        },
    ),
)
