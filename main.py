# main.py
import argparse
from tokenizer import tokenize
from parser import parse
from generator import generate_html

def compile_markdown_to_html(input_file, output_file):
    """
    The main compilation pipeline.
    """
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            markdown_content = f.read()

        # 1. Lexical Analysis
        tokens = tokenize(markdown_content)
        print("--- TOKENS ---")
        for token in tokens:
            print(token)

        # 2. Syntax Analysis
        ast = parse(tokens)
        print("\n--- ABSTRACT SYNTAX TREE ---")
        import json
        print(json.dumps(ast, indent=2))
        
        # 3. Code Generation
        html_content = generate_html(ast)
        print("\n--- GENERATED HTML ---")
        print(html_content)
        
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(html_content)
            
        print(f"\nSuccessfully compiled {input_file} to {output_file}")

    except FileNotFoundError:
        print(f"Error: Input file '{input_file}' not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Compile Markdown to HTML.")
    parser.add_argument('input_file', help="The input Markdown file.")
    parser.add_argument('-o', '--output', dest='output_file', 
                        default='output.html', help="The output HTML file (default: output.html).")
    
    args = parser.parse_args()
    
    compile_markdown_to_html(args.input_file, args.output_file)