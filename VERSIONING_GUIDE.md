# Semantic Versioning Guide

## Core Concepts

Semantic versioning uses a three-part version number: **MAJOR.MINOR.PATCH**

### Version Components

1. **PATCH** (rightmost): Bug fixes and minor changes
   - No API changes
   - Backward compatible
   - Safe to update automatically

2. **MINOR** (middle): New features
   - Adds functionality
   - Backward compatible
   - Existing code continues to work

3. **MAJOR** (leftmost): Breaking changes
   - API changes that break compatibility
   - Requires code changes in dependent projects
   - Signals careful review needed before upgrading

## Decision Tree

```
Did you fix a bug without changing the API?
└─ YES → Bump PATCH

Did you add new functionality in a backward-compatible way?
└─ YES → Bump MINOR

Did you make incompatible API changes?
└─ YES → Bump MAJOR
```

## Real-World Examples

### PATCH Scenarios (1.2.3 → 1.2.4)
- Fixed null pointer exception
- Corrected documentation typos
- Improved internal algorithm performance
- Fixed security vulnerability without API changes

### MINOR Scenarios (1.2.4 → 1.3.0)
- Added new optional configuration parameter
- Introduced new utility function
- Added support for additional file format
- Deprecated old function (but still works)

### MAJOR Scenarios (1.3.0 → 2.0.0)
- Removed deprecated functions
- Changed required function parameters
- Renamed public classes or methods
- Changed default behavior significantly
- Upgraded to incompatible dependency version

## Best Practices

1. **Start at 0.1.0** for initial development
2. **Use 1.0.0** for first stable public release
3. **Never reuse version numbers** once published
4. **Document changes** in CHANGELOG.md
5. **Tag releases** in version control
6. **Automate versioning** with tools like bump2version
