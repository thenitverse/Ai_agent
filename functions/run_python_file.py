import os
import subprocess
from google.genai import types
def run_python_file(working_directory, file_path, args=None):
    try:
        wr_dir = os.path.abspath(working_directory)
        abs_file = os.path.abspath(os.path.join(working_directory,file_path))

        
        common_path = os.path.commonpath([wr_dir,abs_file])
        if common_path != wr_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(abs_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", abs_file]
        if args:
            command.extend(args)

        result = subprocess.run(command,cwd=wr_dir,text=True,capture_output=True,timeout=30)
        output = []
        if result.returncode!=0:
            output.append(f"Process exited with code {result.returncode}")
        if result.stdout:
            output.append(f"STDOUT: {result.stdout}")
        if result.stderr:
            output.append(f"STDERR: {result.stderr}")
        if not result.stdout and not result.stderr:
            output.append("No output produced")
        
        return "\n".join(output)
    except Exception as e:
       return f"Error: executing Python file: {e}"


schema_run_python_file = types.FunctionDeclaration(
name="run_python_file",
description="it runs the python code file",
parameters=types.Schema(required = ["file_path"],
    type=types.Type.OBJECT,
    properties={
        "file_path": types.Schema(type=types.Type.STRING,
            description="it is the path to the file to run",
            ),
        "args": types.Schema(type = types.Type.ARRAY,
                             items= types.Schema(type = types.Type.STRING),
            description="a list of string values"),
        
        },
    ),
)