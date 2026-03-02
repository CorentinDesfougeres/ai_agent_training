import os
from config import MAX_CHARS


def get_file_content(working_directory, file_path):
    try:
        work_abs_path = os.path.abspath(working_directory)
        target_file = os.path.join(work_abs_path, file_path)
        target_file = os.path.normpath(target_file)

        if work_abs_path != os.path.commonpath([work_abs_path, target_file]):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" is not a file'
        
        with open(target_file, 'r') as file:
            content = file.read(MAX_CHARS)
            if file.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            return content
    
    except Exception as e:
        return f"Error: {str(e)}"