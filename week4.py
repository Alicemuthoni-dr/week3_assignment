import os

def modify_content(content):
    """Example modification function - converts text to uppercase"""
    return content.upper()

def main():
    print("File Content Modifier")
          
    with open("example.txt", "w") as file:
    file.write("""This is an example file.\n
           file.write("It contains some sample text.\n") 
          file.write("You can use this text program.\n") 
            file.write("The last line.\n")
            file,write("The end.\n""")
    
    print("Created 'example.txt' for testing")
    
    while True:
        try:
            # Get input filename from user
            filename = input("\nEnter the filename to read: ").strip()
            
            if not filename:
                print("Please enter a filename.")
                continue
                
            # Check if file exists
            if not os.path.exists(filename):
                print("Error: The file '{filename}' does not exist.")
                continue
                
            # Check if it's actually a file
            if not os.path.isfile(filename):
                print("Error: '{filename}' is not a file.")
                continue
                
            # Try to read the file
            try:
                with open(filename, 'r', encoding='utf-8') as file:
                    content = file.read()
                print("Successfully read '{filename}'")
                break
                
            except PermissionError:
                print("Error: Permission denied to read '{filename}'")
            except UnicodeDecodeError:
                print("Error: Could not decode the file '{filename}'. It may be a binary file.")
            except Exception as e:
                print("Error reading file: {str(e)}")
                
        except KeyboardInterrupt:
            print("\nOperation cancelled by user.")
            return
        except Exception as e:
            print("An unexpected error occurred: {str(e)}")
    
    # Modify the content
    modified_content = modify_content(content)
    
    # Get output filename from user
    while True:
        output_filename = input("\nEnter the output filename: ").strip()
        
        if not output_filename:
            print("Please enter an output filename.")
            continue
            
        if os.path.exists(output_filename):
            overwrite = input(f"'{output_filename}' already exists. Overwrite? (y/n): ").strip().lower()
            if overwrite != 'y':
                continue
                
        try:
            with open(output_filename, 'w', encoding='utf-8') as file:
                file.write(modified_content)
            print("Successfully wrote modified content to '{output_filename}'")
            break
            
        except PermissionError:
            print("Error: Permission denied to write to '{output_filename}'")
        except Exception as e:
            print("Error writing file: {str(e)}")

if __name__ == "__main__":
    main()