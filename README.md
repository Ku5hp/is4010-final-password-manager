# is4010-final-password-manager

Secure, minimal command-line password manager implemented in Python.

![Tests](https://github.com/Ku5hp/is4010-final-password-manager/actions/workflows/tests.yml/badge.svg)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)

This project provides a small, secure-by-design CLI password manager that stores credentials encrypted with a master password.

## CI status badge

The CI status badge above points to the GitHub Actions workflow in this repository. After you push this project to a _public_ GitHub repository and the workflow runs, the badge will display the current test status.

If you need to add or recreate the badge manually, use this exact markdown (it already references your repo):

```markdown
![Tests](https://github.com/Ku5hp/is4010-final-password-manager/actions/workflows/tests.yml/badge.svg)
```

You can also link the badge to the Actions page:

```markdown
[![Tests](https://github.com/Ku5hp/is4010-final-password-manager/actions/workflows/tests.yml/badge.svg)](https://github.com/Ku5hp/is4010-final-password-manager/actions)
```

Notes:

- GitHub will display the badge correctly once the repository is created and the workflow has run at least once.
- If you rename the repository, update the URL to match `https://github.com/<your-username>/<your-repo>/actions/workflows/tests.yml/badge.svg`.

## Table of Contents

- [Installation](#installation)
- [Usage](#usage)
- [Features](#features)
- [Testing](#testing)
- [AI-Assisted Development](#ai-assisted-development)
- [License](#license)

# is4010-final-password-manager

Secure, minimal command-line password manager implemented in Python.

![Tests](https://github.com/Ku5hp/is4010-final-password-manager/actions/workflows/tests.yml/badge.svg)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)

This project provides a small, secure-by-design CLI password manager that stores credentials encrypted with a master password.

## Table of Contents

- [Installation](#installation)
- [Usage](#usage)
- [Features](#features)
- [Testing](#testing)
- [AI-Assisted Development](#ai-assisted-development)
- [License](#license)

## Installation

1. Clone the repository:

```bash
git clone https://github.com/Ku5hp/is4010-final-password-manager.git
cd is4010-final-password-manager
```

2. Create a virtual environment (recommended) and install dependencies:

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Optional: install the package in editable mode (adds the `pwman` console command):

```bash
python3 -m pip install -e .
# now you can run the CLI with the `pwman` command
pwman --help
```

## Usage

Run the CLI with Python:

```bash
python -m password_manager.main init
# follow prompts to set a master password

python -m password_manager.main add
# follow prompts to add a new credential

python -m password_manager.main list
python -m password_manager.main get github --show
python -m password_manager.main delete github
python -m password_manager.main generate --length 20
```

Or, if you installed the package (`pip install -e .`), use the `pwman` console script:

```bash
pwman init
pwman add
pwman list
pwman get github --show
pwman generate --length 20
```

Example output (adding a credential):

```
Initializing password store.
Master password:
Confirm master password:
Initialized and created encrypted store at data/
```

## Features

- Initialize an encrypted credential store
- Add / Get / List / Delete credentials
- Generate secure random passwords
- Encrypted storage using PBKDF2-HMAC-SHA256 + Fernet (cryptography)
- Tests covering utilities and storage

## Testing

Run the test suite with pytest:

```bash
pytest -q
```

## AI-Assisted Development

This project was developed with AI assistance (see `AGENTS.md`) using tools like ChatGPT and GitHub Copilot to bootstrap code and tests. All code was reviewed and adapted manually.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
