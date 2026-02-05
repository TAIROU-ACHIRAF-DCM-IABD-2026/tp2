# Semantic Versioning Demo

## Format: MAJOR.MINOR.PATCH

- **MAJOR**: Breaking changes (incompatible API changes)
- **MINOR**: New features (backward compatible)
- **PATCH**: Bug fixes (backward compatible)

## Setup

```bash
pip install -r requirements.txt
```

## Run Demo

```bash
python demo.py
```

## Run Tests

```bash
python -m unittest test_version.py
```

## Build Executable

```bash
# Install dependencies including PyInstaller
pip install -r requirements.txt

# Build executable
pyinstaller --onefile --name semver-demo demo.py

# Or using Makefile
make build

# Executable will be in dist/semver-demo (or dist/semver-demo.exe on Windows)
./dist/semver-demo
```

## Version Management with bump2version

### Bump PATCH (1.0.0 → 1.0.1)
Use for bug fixes that don't change the API:
```bash
bump2version patch
```
**Examples:**
- Fixed a calculation error
- Corrected typos in error messages
- Performance improvements without API changes

### Bump MINOR (1.0.1 → 1.1.0)
Use for new backward-compatible features:
```bash
bump2version minor
```
**Examples:**
- Added new optional parameters to existing functions
- Introduced new methods/classes
- Added new functionality without breaking existing code

### Bump MAJOR (1.1.0 → 2.0.0)
Use for breaking changes:
```bash
bump2version major
```
**Examples:**
- Removed or renamed public functions/classes
- Changed function signatures (removed parameters)
- Changed return types or behavior of existing methods
- Removed deprecated features

## Configuration

The `.bumpversion.cfg` file manages version tracking across:
- `VERSION` - Single source of truth for version number
- `setup.py` - Package version (reads from VERSION)
- `version.py` - Module version constant

Each bump command automatically:
1. Updates version in all configured files
2. Creates a git commit
3. Creates a git tag

## Version File

The `VERSION` file serves as the single source of truth. Other files read from it:
```python
# In setup.py or version.py
from pathlib import Path
version = Path("VERSION").read_text().strip()
```

## GitLab CI/CD

The `.gitlab-ci.yml` automates version bumping on the `develop` branch:

### Automatic Version Bumping

Versions are bumped based on commit messages:
- **PATCH** (default): Regular commits → `1.0.0 → 1.0.1`
- **MINOR**: Include `[minor]` in commit message → `1.0.1 → 1.1.0`
- **MAJOR**: Include `[major]` in commit message → `1.1.0 → 2.0.0`

### Examples

```bash
# Patch bump (default)
git commit -m "fix: corrected calculation error"

# Minor bump
git commit -m "[minor] feat: added new export function"

# Major bump
git commit -m "[major] breaking: removed legacy API"
```

### Setup Requirements

The CI uses GitLab's built-in `CI_JOB_TOKEN` for authentication - no manual token setup required. Just push to the `develop` branch to trigger automatic versioning.
