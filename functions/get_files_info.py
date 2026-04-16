import os
from google.genai import types

def get_files_info(working_directory, directory="."):

    try:
        working_path_abs = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(working_path_abs,directory))
        
        valid_target_dir = os.path.commonpath([working_path_abs,target_path]) == working_path_abs
        
        if valid_target_dir is False:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        
        if os.path.isdir(target_path) is False:
            return f'Error: "{directory}" is not a directory'
        
        lines = []
        for items in os.listdir(target_path):
            item_path = os.path.join(target_path,items)
            file_size = os.path.getsize(item_path)
            is_directory = os.path.isdir(item_path)
            line_path = f"- {items}: file_size={file_size} bytes, is_dir={is_directory}"

            lines.append(line_path)
        return "\n".join(lines)
            

    except Exception as e:
        return f"Error: {e}"



schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)