# generator.py

def generate_html(ast_node):
    """
    Walks the AST and generates the final HTML output.
    """
    node_type = ast_node.get('type')
    
    if node_type == 'DOCUMENT':
        return '\n'.join(generate_html(child) for child in ast_node['children'])
        
    elif node_type == 'HEADING':
        level = ast_node['level']
        content = ''.join(generate_html(child) for child in ast_node['children'])
        return f'<h{level}>{content}</h{level}>'
        
    elif node_type == 'PARAGRAPH':
        content = ''.join(generate_html(child) for child in ast_node['children'])
        return f'<p>{content}</p>'
        
    elif node_type == 'ULIST':
        items = '\n'.join(generate_html(child) for child in ast_node['children'])
        return f'<ul>\n{items}\n</ul>'

    elif node_type == 'OLIST':
        items = '\n'.join(generate_html(child) for child in ast_node['children'])
        return f'<ol>\n{items}\n</ol>'

    elif node_type == 'LIST_ITEM':
        content = ''.join(generate_html(child) for child in ast_node['children'])
        return f'  <li>{content}</li>'
        
    elif node_type == 'BOLD':
        content = ''.join(generate_html(child) for child in ast_node['children'])
        return f'<b>{content}</b>'

    elif node_type == 'ITALIC':
        content = ''.join(generate_html(child) for child in ast_node['children'])
        return f'<i>{content}</i>'
        
    elif node_type == 'TEXT':
        return ast_node['value']
        
    else:
        raise ValueError(f"Unknown AST node type: {node_type}")