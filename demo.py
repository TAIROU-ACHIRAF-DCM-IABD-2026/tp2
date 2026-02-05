from version import SemanticVersion

# Initialize artifact version
artifact = SemanticVersion(1, 0, 0)
print(f"Initial release: {artifact}")

# Bug fix - increment PATCH
artifact.bump_patch()
print(f"Bug fix: {artifact}")

# New feature (backward compatible) - increment MINOR
artifact.bump_minor()
print(f"New feature: {artifact}")

# Another feature
artifact.bump_minor()
print(f"Another feature: {artifact}")

# Breaking change - increment MAJOR
artifact.bump_major()
print(f"Breaking change: {artifact}")
