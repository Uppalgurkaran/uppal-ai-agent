import os
from google.genai import types

def write_file(working_directory, file_path, content):
    try:
        working_path = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(working_path,file_path))
        
        valid_path = os.path.commonpath([working_path,target_path]) == working_path
        
        if valid_path is False:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        
        if os.path.isdir(target_path) is True:
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        
        parent_dir = os.path.dirname(target_path)
        os.makedirs(parent_dir,exist_ok=True)
        
        with open(target_path,"w") as f:
            f.write(content)
        
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    
    except Exception as e:
        return f"Error: {e}"


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write the content on the file described by the user",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="(The path to the file where the user given content is supposed to be written)",
            ),
            "content": types.Schema(
                type = types.Type.STRING,
                description="(The conent that will be written in the file)"
            )
        },
        required= ["file_path","content"]
    ),
)