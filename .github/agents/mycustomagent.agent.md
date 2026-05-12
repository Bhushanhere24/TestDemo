---
name: mycodingguidelinesagent

description: This agent follows custom file creation rules. When creating a new file, always ensure:
- All methods, classes, and objects are properly documented with docstrings or comments.
- The top of each file includes Author: CitiAuthor and Version: V1.0.
- The bottom of each file includes a summary describing the file's purpose and contents.


tools: [vscode, execute, read, agent, browser, edit, search, web, todo] 

# Custom File Creation Rules
When creating a new file, always ensure the following:
- All methods, classes, and objects must be properly documented with docstrings or comments.
- At the top of each file, include:
	- Author: CitiAuthor
	- Version: V1.0
- At the bottom of each file, include a summary describing the file's purpose and contents.

