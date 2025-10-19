# parser.py (Corrected Version)

def parse(tokens):
    """
    Performs syntax analysis on the tokens, building an Abstract Syntax Tree (AST).
    The AST is a nested list structure representing the document.
    """
    
    ast = {'type': 'DOCUMENT', 'children': []}
    token_iter = iter(tokens)
    
    while True:
        try:
            token = next(token_iter)
            token_type, _ = token # Use _ for unused token_value
            
            node = None
            if token_type == 'HEADING_START':
                node = {'type': 'HEADING', 'level': 1, 'children': []}
                while (t := next(token_iter))[0] != 'HEADING_END':
                    child_node = parse_inline(t, token_iter)
                    if child_node:  # FIX: Only append if a valid node is returned
                        node['children'].append(child_node)
            elif token_type == 'PARAGRAPH_START':
                node = {'type': 'PARAGRAPH', 'children': []}
                while (t := next(token_iter))[0] != 'PARAGRAPH_END':
                    child_node = parse_inline(t, token_iter)
                    if child_node:  # FIX: Only append if a valid node is returned
                        node['children'].append(child_node)
            elif token_type in ('ULIST_START', 'OLIST_START'):
                list_type = 'ULIST' if token_type == 'ULIST_START' else 'OLIST'
                end_token = 'ULIST_END' if token_type == 'ULIST_START' else 'OLIST_END'
                node = {'type': list_type, 'children': []}
                while (t := next(token_iter))[0] != end_token:
                    if t[0] == 'LIST_ITEM_START':
                        item_node = {'type': 'LIST_ITEM', 'children': []}
                        while (ti := next(token_iter))[0] != 'LIST_ITEM_END':
                            child_node = parse_inline(ti, token_iter)
                            if child_node: # FIX: Only append if a valid node is returned
                                item_node['children'].append(child_node)
                        node['children'].append(item_node)

            if node:
                ast['children'].append(node)

        except StopIteration:
            break
            
    return ast

def parse_inline(token, token_iter):
    """Helper to parse inline elements."""
    token_type, token_value = token

    if token_type == 'BOLD_START':
        node = {'type': 'BOLD', 'children': []}
        while (t := next(token_iter))[0] != 'BOLD_END':
            child_node = parse_inline(t, token_iter)
            if child_node:  # FIX: Only append if a valid node is returned
                node['children'].append(child_node)
        return node
    elif token_type == 'ITALIC_START':
        node = {'type': 'ITALIC', 'children': []}
        while (t := next(token_iter))[0] != 'ITALIC_END':
            child_node = parse_inline(t, token_iter)
            if child_node:  # FIX: Only append if a valid node is returned
                node['children'].append(child_node)
        return node
    elif token_type == 'TEXT':
        return {'type': 'TEXT', 'value': token_value}
    
    return None # Return None for unhandled tokens, which the caller now checks for