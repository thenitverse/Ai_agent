import os
from google.genai import types
def write_file(working_directory,file_path,content):
    try:
        abs_working = os.path.abspath(working_directory)
        abs_file = os.path.abspath(os.path.join(working_directory,file_path))
        parent_dir = os.path.dirname(abs_file)
        

        if not  os.path.commonpath([abs_working,abs_file]) == abs_working:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(abs_file):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        os.makedirs(parent_dir,exist_ok=True)
        with open(abs_file,"w") as f:
            f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error: {e}"
    


schema_write_file = types.FunctionDeclaration(
name="write_file",
description="it overwrites the contents of a file",
parameters=types.Schema(required = ["file_path","content"],
    type=types.Type.OBJECT,
    properties={
        "file_path": types.Schema(type=types.Type.STRING,
            description="it is the path to the file to write",
            ),
        "content": types.Schema(type = types.Type.STRING,
            description = "the content to write to the file"),
        },
    ),
)