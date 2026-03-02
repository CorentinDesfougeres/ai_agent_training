import os
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself).",
            ),
        },
    ),
)

def get_files_info(working_directory :str, directory :str ="."):
    try:
        work_abs_path = os.path.abspath(working_directory)
        target_directory = os.path.join(work_abs_path, directory)
        target_directory = os.path.normpath(target_directory)

        if work_abs_path != os.path.commonpath([work_abs_path, target_directory]):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(target_directory):
            return f'Error: "{directory}" is not a directory'

        info = []
        for item in os.listdir(target_directory):
            item_path = os.path.join(target_directory, item)
            file_size = os.path.getsize(item_path)
            is_dir = os.path.isdir(item_path)
            info.append(f'- {item}: file_size={file_size} bytes, is_dir={is_dir}')
        return "\n".join(info)
    except Exception as e:
        return f"Error: {str(e)}"
