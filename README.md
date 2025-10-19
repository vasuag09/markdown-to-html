# MarkPyCompiler

A simple Markdown to HTML compiler built in Python for a Compiler Design course.
This project demonstrates the classic compiler pipeline: Lexical Analysis, Parsing into an Abstract Syntax Tree (AST), and Code Generation.

## Features

- Headings (`# ...`)
- Bold text (`**...**`)
- Italic text (`*...*`)
- Unordered lists (`- ...`)
- Ordered lists (`1. ...`)
- Paragraphs

## How to Run

1.  Make sure you have Python 3.8+ installed.
2.  Save all the project files (`main.py`, `tokenizer.py`, `parser.py`, `generator.py`) in a single directory called `markpy_compiler`.
3.  Create an example input file, e.g., `sample.md`.
4.  Run the compiler from your terminal, from outside the `markpy_compiler` directory:

    ```bash
    python markpy_compiler/main.py sample.md -o my_page.html
    ```

This will read `sample.md`, compile it, and write the output to `my_page.html`.

## Project Structure

- `main.py`: The command-line entry point that orchestrates the compilation process.
- `tokenizer.py`: The Lexer, responsible for converting the source text into a stream of tokens.
- `parser.py`: The Parser, responsible for building an Abstract Syntax Tree (AST) from the tokens.
- `generator.py`: The Code Generator, which walks the AST to produce the final HTML code.