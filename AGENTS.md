# AI-assisted development notes

This project was developed with assistance from AI tools to speed up boilerplate, suggest test patterns, and review documentation.

Tools used

- ChatGPT / OpenAI: generated scaffolding for files, tests, and workflow suggestions.
- GitHub Copilot: inline code completions and small refactors during editing.

How AI was used

- Bootstrapped the project structure and wrote initial implementations for the CLI and storage.
- Created unit tests and CLI integration tests using pytest and Click's CliRunner.
- Drafted README and AGENTS.md content.

Prompts and examples

- "Create a Python CLI password manager using click and cryptography with commands init/add/get/list/delete/generate"
- "Write pytest tests for storage initialization, add/get/delete and wrong master password cases"

Reflection

- AI accelerated repetitive parts like test stubs and README templates. All generated code and tests were reviewed and adjusted manually to ensure correctness and to fit course requirements.
- Limitations: AI suggestions sometimes require refinement for error handling and secure defaults; always review cryptography usage carefully before trusting in production.
