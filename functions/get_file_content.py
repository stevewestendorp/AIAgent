import os
from config import CHAR_LIMIT

def get_file_content(working_directory, file_path):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        if not valid_target_file:
            return (f'Error: Cannot list "{file_path}" as it is outside the permitted working directory')
        if not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        with open(target_file, 'r') as f:
            file_content_string = f.read(CHAR_LIMIT)
            if f.read(1):
                file_content_string += f'[...File "{file_path}" truncated at {CHAR_LIMIT} characters]'
        return file_content_string
    except Exception as e:
        return f"Error: {e}"