import os
from google.genai import types


def get_file_content(working_directory,file_path):
    try:
        working_path = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(working_path,file_path))
            
        valid_path = os.path.commonpath([working_path,target_path]) == working_path
            
        if valid_path is False:
            return f"Error: Cannot read \"{file_path}\" as it is outside the permitted working directory"
            
        if os.path.isfile(target_path) is False:
            return f"Error: File not found or is not a regular file: {target_path}"
        
        max_chars = 10000

        with open(target_path,"r") as f:
            file_content_string = f.read(max_chars)
            if f.read(1):
                file_content_string += f"[...File \"{file_path}\" truncated at {max_chars} characters]"
        return file_content_string
            
    except Exception as e:
        return f"Error: {e}"


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the files and print it's content upto 10000 characters",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="(The path to the file whose content will be printed)",
            ),
        },
        required=["file_path"]
    ),
)