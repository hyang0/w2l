import sys
import re
import os
import argparse

def convert_path_to_linux(match):
    drive = match.group(1).lower()
    # Get the rest of the path
    path_content = match.group(2)
    # Replace backslashes with forward slashes
    path_content = path_content.replace('\\', '/')
    return f"/{drive}/{path_content}"

def convert_path_to_win(match):
    drive = match.group(1).lower()
    # Get the rest of the path (Group 2 might be None if the regex makes it optional, 
    # but our regex below ensures it captures the slash if present)
    path_content = match.group(2) if match.group(2) else ""
    
    # Replace forward slashes with backslashes
    path_content = path_content.replace('/', '\\')
    
    # If the path content was just "/" or started with "/", it will now start with "\"
    # e.g. /c/bin -> c:\bin
    # /c/ -> c:\
    # /c -> c:
    return f"{drive}:{path_content}"

def process_text(text, to_windows=False):
    if to_windows:
        # Linux (Git Bash/WSL) style to Windows
        # Matches /c/path/to/file or /c or /c/
        # Group 1: Drive letter
        # Group 2: The rest of the path (starting with /)
        # We exclude common separators and quotes to avoid matching too much in strings
        pattern = r'/([a-zA-Z])(/[^<>:"|?*;\'\n\r]*)?'
        return re.sub(pattern, convert_path_to_win, text)
    else:
        # Windows to Linux
        # ([a-zA-Z]):\\  -> Match Drive letter (group 1) followed by :\
        # ( ... )        -> Group 2: The path content
        pattern = r'([a-zA-Z]):\\([^<>:"|?*;\'\n\r]*)'
        return re.sub(pattern, convert_path_to_linux, text)

def main():
    parser = argparse.ArgumentParser(description='Convert paths between Windows and Linux formats.')
    parser.add_argument('text', nargs='*', help='The text containing paths to convert.')
    parser.add_argument('-w', '--to-win', action='store_true', help='Convert Linux paths to Windows paths.')
    # -l is implied default, but we can allow it for clarity/scripting
    parser.add_argument('-l', '--to-linux', action='store_true', help='Convert Windows paths to Linux paths (default).')
    
    args = parser.parse_args()
    
    input_data = ""
    
    if args.text:
        # Join arguments with space to handle multiple args
        input_data = " ".join(args.text)
    elif not sys.stdin.isatty():
        # Check for stdin (pipe)
        input_data = sys.stdin.read()
    else:
        parser.print_help()
        sys.exit(1)

    if input_data:
        # Determine direction
        to_windows = args.to_win
        # If both are set, maybe warn? But let's just let -w take precedence or last one?
        # Standard argparse doesn't handle mutually exclusive bools automatically unless in group.
        # But here default is linux. If -w is present, we go to windows.
        
        result = process_text(input_data, to_windows=to_windows)
        print(result)

if __name__ == "__main__":
    main()
