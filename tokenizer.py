# tokenizer.py (Corrected and Robust Version)
import re

def tokenize(markdown_text):
    """
    Performs lexical analysis on the Markdown text. This version correctly
    separates block-level tokenizing from inline tokenizing.
    """
    tokens = []
    # First, split the text into major blocks based on blank lines.
    blocks = markdown_text.strip().split('\n\n')

    for block in blocks:
        if not block.strip():
            continue

        # Check for block-level elements
        if re.match(r'^# .+', block):
            lines = block.split('\n')
            # In case of multiple lines in a heading block, treat first as heading
            heading_line = lines[0]
            match = re.match(r'^(#+) (.*)', heading_line)
            if match:
                level = len(match.group(1))
                content = match.group(2)
                tokens.append(('HEADING_START', level))
                tokens.extend(tokenize_inline(content))
                tokens.append(('HEADING_END', level))
            # Handle any subsequent lines in the same block as paragraphs
            if len(lines) > 1:
                paragraph_text = ' '.join(lines[1:])
                tokens.append(('PARAGRAPH_START', None))
                tokens.extend(tokenize_inline(paragraph_text))
                tokens.append(('PARAGRAPH_END', None))
        
        elif re.match(r'^\* |^- |^\+ ', block) or re.match(r'^\d+\. ', block):
            is_ordered = re.match(r'^\d+\. ', block)
            list_type = 'OLIST' if is_ordered else 'ULIST'
            tokens.append((f'{list_type}_START', None))
            
            items = block.split('\n')
            for item in items:
                match = re.match(r'^(?:\* |^- |\+ |\d+\. )(.*)', item)
                if match:
                    content = match.group(1)
                    tokens.append(('LIST_ITEM_START', None))
                    tokens.extend(tokenize_inline(content))
                    tokens.append(('LIST_ITEM_END', None))
            tokens.append((f'{list_type}_END', None))

        else:
            # It's a paragraph
            paragraph_text = block.replace('\n', ' ')
            tokens.append(('PARAGRAPH_START', None))
            tokens.extend(tokenize_inline(paragraph_text))
            tokens.append(('PARAGRAPH_END', None))
            
    return tokens

def tokenize_inline(text):
    """
    Tokenizes inline markdown elements like bold and italic.
    This function now uses its own, specific regex.
    """
    # Inline patterns are processed in order of precedence.
    # We find all matches, sort them by position, and process them.
    patterns = [
        ('BOLD', r'\*\*(.*?)\*\*'),
        ('ITALIC', r'\*(.*?)\*'),
    ]

    # Find all matches and their positions
    matches = []
    for kind, pattern in patterns:
        for match in re.finditer(pattern, text):
            matches.append((match.start(), match.end(), kind, match.group(1)))
    
    # Sort matches by their starting position
    matches.sort()

    tokens = []
    last_index = 0
    for start, end, kind, content in matches:
        # Add any plain text before this match
        if start > last_index:
            tokens.append(('TEXT', text[last_index:start]))
        
        # Add the token for the match itself
        tokens.append((f'{kind}_START', None))
        tokens.extend(tokenize_inline(content)) # Recursive call for nested elements
        tokens.append((f'{kind}_END', None))
        
        last_index = end
    
    # Add any remaining plain text after the last match
    if last_index < len(text):
        tokens.append(('TEXT', text[last_index:]))
        
    return tokens