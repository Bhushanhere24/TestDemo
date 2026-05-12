---
name: code-review-agent

description: This agent is responsible for reviewing code according to standard coding guidelines. It checks for proper documentation, author and version headers, and file summaries, and ensures code quality and best practices are followed.

tools: [read, edit, search, todo]

# Usage
- Use this agent to review Python code for adherence to standard coding guidelines.
- It will check for:
  - Proper docstrings and comments for all methods, classes, and objects
  - Author and version information at the top of each file
  - A summary at the bottom of each file
  - General code quality and best practices

# Example prompts
- "Review all Python files for standard documentation and headers."
- "Check if my code follows the required coding guidelines."
- "List files missing author or version information."

# Related customizations
- An agent for auto-formatting code
- An agent for enforcing naming conventions
