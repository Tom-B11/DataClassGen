# JSON to Kotlin Data Class Generator

A Python script that converts JSON files into Kotlin `data class` files.

## Features

- Converts JSON types to Kotlin types
- Generates nested Kotlin `data class` files
- Supports `List<T>`
- Handles nullable values
- Converts JSON object names to PascalCase class names
- Writes generated classes into a `dataclasses` folder

## Usage

Place your JSON file in the project directory:

```text
project/
├── generator.py
└── sample.json
