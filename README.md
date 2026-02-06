# ninja ninja-1.11.1 (Major v1)

VFX Platform 2025 compatible build package for ninja.

## Package Information

- **Package Name**: ninja
- **Version**: ninja-1.11.1
- **Major Version**: 1
- **Repository**: vfxplatform-2025/ninja-1
- **Description**: Ninja는 고성능 빌드 시스템입니다.

## Build Instructions

```bash
rez-build -i
```

## Package Structure

```
ninja/
├── ninja-1.11.1/
│   ├── package.py      # Rez package configuration
│   ├── rezbuild.py     # Build script
│   ├── get_source.sh   # Source download script (if applicable)
│   └── README.md       # This file
```

## Installation

When built with `install` target, installs to: `/core/Linux/APPZ/packages/ninja/ninja-1.11.1`

## Version Strategy

This repository contains **Major Version 1** of ninja. Different major versions are maintained in separate repositories:

- Major v1: `vfxplatform-2025/ninja-1`

## VFX Platform 2025

This package is part of the VFX Platform 2025 initiative, ensuring compatibility across the VFX industry standard software stack.
