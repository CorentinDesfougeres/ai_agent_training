import os

def write_file(working_directory, file_path, content):
    try:
        work_abs_path = os.path.abspath(working_directory)
        target_file = os.path.join(work_abs_path, file_path)
        target_file = os.path.normpath(target_file)

        if work_abs_path != os.path.commonpath([work_abs_path, target_file]):
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if os.path.isdir(target_file):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        
        os.makedirs(os.path.dirname(target_file), exist_ok=True)
        with open(target_file, 'w') as file:
            file.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error: {str(e)}"