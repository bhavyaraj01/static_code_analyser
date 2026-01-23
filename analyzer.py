import ast

class CodeComplexityVisitor(ast.NodeVisitor):
    def __init__(self):
        self.report = {}
        self.current_function = None

    def visit_FunctionDef(self, node):
        self.current_function = node.name
        self.report[self.current_function] = 1 
        self.generic_visit(node)
        self.current_function = None

    def _add_complexity(self, node):
        if self.current_function:
            self.report[self.current_function] += 1
        self.generic_visit(node)
    
    def visit_If(self, node): self._add_complexity(node)
    def visit_For(self, node): self._add_complexity(node)
    def visit_While(self, node): self._add_complexity(node)
    def visit_ExceptHandler(self, node): self._add_complexity(node)

class ImportVisitor(ast.NodeVisitor):
    def __init__(self):
        self.imported_names = set()

    def visit_Import(self, node):
        for alias in node.names:
            name = alias.asname if alias.asname else alias.name.split('.')[0]
            self.imported_names.add(name)
        self.generic_visit(node)

    def visit_ImportFrom(self, node):
        for alias in node.names:
            name = alias.asname if alias.asname else alias.name
            self.imported_names.add(name)
        self.generic_visit(node)

class UsageVisitor(ast.NodeVisitor):
    def __init__(self):
        self.used_names = set()

    def visit_Name(self, node):
        if isinstance(node.ctx, ast.Load):
            self.used_names.add(node.id)
        self.generic_visit(node)

class FunctionCallVisitor(ast.NodeVisitor):
    def __init__(self):
        self.defined_functions = set()
        self.called_functions = set()

    def visit_FunctionDef(self, node):
        self.defined_functions.add(node.name)
        self.generic_visit(node)

    def visit_Call(self, node):
        if isinstance(node.func, ast.Name):
            self.called_functions.add(node.func.id)
        self.generic_visit(node)