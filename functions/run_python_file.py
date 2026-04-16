import os
import subprocess
from google.genai import types

def run_python_file(working_directory,file_path, args=None):
    try:
        abs_working_dir = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(abs_working_dir,file_path))

        valid_path = os.path.commonpath([abs_working_dir,target_path]) == abs_working_dir 

        if valid_path is False:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if os.path.isfile(target_path) is False:
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_path]
        if args != None:
            command.extend(args)
        
        result = subprocess.run(
            command,
            cwd=abs_working_dir,
            capture_output=True,
            text=True,
            timeout=30,
        )

        output = []

        if result.returncode != 0:
            output.append(f"Process exited with code {result.returncode}")
        if result.stdout == "" and result.stderr == "":
            output.append(f"No output produced")
        if result.stdout != "":
            output.append(f"STDOUT:\n{result.stdout}")
        if result.stderr != "":
            output.append(f"STDERR:\n{result.stderr}")
        
        return "\n".join(output)


    except Exception as e:
        return f"Error: executing Python file: {e}"
    

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs the python file based on the user command",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="(Path to the file that user mentioned)"
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                ),
                description="(Optional argument which is None by default)"
            ),
        },
        required=["file_path"]
    ),
)