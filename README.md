
File Content Modifier Program

A Python program that reads text files, modifies their content, and writes the results to new files with comprehensive error handling.

 📋 Prerequisites

Before running the main program, you need to have:
- Python 3.x installed
- A text file to modify (e.g., `example.txt`)

🚀 Quick Start

 Step 1: Create an Input File
First, create `example.txt` in the same folder as the program:

Option A: Use the included file creator
bash
python create_example.py
*Option B: Create manually
Create a file named `example.txt` with content like:

This is my sample file.
It contains multiple lines.
Use this to test the program.


Step 2: Run the Main Program
bash
python file_modifier.py


 Step 3: Follow the Prompts

Enter the filename to read: example.txt
Enter the output filename: modified_file.txt


🎯 How It Works

1. Input: Program reads your original file (`example.txt`)
2. Processing: Modifies content according to the `modify_content()` function
3. Output: Creates a new file with modified content
4. Safety: Original file remains completely unchanged

 ⚙ Customization

Edit the `modify_content()` function to change the transformation:

Basic Examples:

Convert to Uppercase:
python
def modify_content(content):
    return content.upper()


Add Line Numbers:
python
def modify_content(content):
    lines = content.splitlines()
    return '\n'.join([f"{i+1}: {line}" for i, line in enumerate(lines)])


Text Replacement:
python
def modify_content(content):
    return content.replace("old", "new").replace("test", "example")


🛡 Error Handling

The program handles common issues:
- ✅ File not found errors
- ✅ Permission denied errors  
- ✅ Encoding problems
- ✅ Overwrite protection
- ✅ User interruptions (Ctrl+C)

 📁 File Structure


project_folder/
├── file_modifier.py     # Main program
├── create_example.py    # Helper to create example.txt
├── example.txt          # Your input file (create this first)
├── modified_file.txt    # Output file (created by program)
└── README.md           # This documentation


🐛 Troubleshooting

 Problem: "File doesn't exist" error
Solution: 
bash
Create the example file first
python create_example.py


Problem: Permission errors*Solution: Make sure the file isn't open in another program

 Problem: Encoding issues
Solution: The program uses UTF-8 encoding which handles most text files
📝 Example Usage

Input(`example.txt`):

This is an example file.
You can use this to test the program.
The last line


Output (`modified_file.txt` with uppercase conversion):

THIS IS AN EXAMPLE FILE.
YOU CAN USE THIS TO TEST THE PROGRAM.
THE LAST LINE.


 🔄 Program Flow

1. User runs program
2. Program asks for input filename → User types: `example.txt`
3. Program reads and validates the file
4. Program applies modifications
5. Program asks for output filename → User types: `modified_file.txt`
6. Program creates new file with modified content
7. Success message displayed

 📞 Support

If you encounter issues:
1. Ensure `example.txt` exists in the same folder
2. Check file permissions
3. Verify the file is a plain text file (.txt)

📜 License

Free to use and modify for any purpose.

