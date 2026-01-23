import streamlit as st
import ast
from analyzer import CodeComplexityVisitor, ImportVisitor, UsageVisitor, FunctionCallVisitor

st.set_page_config(page_title="Py-Analyzer", page_icon="🐍", layout="wide")
st.title("🐍 Python Static Code Analyzer")

with st.sidebar:
    st.header("Input Code")
    uploaded_file = st.file_uploader("Upload .py file", type=["py"])

if uploaded_file is not None:
    source_code = uploaded_file.getvalue().decode("utf-8")
    st.code(source_code, language='python')
    
    try:
        tree = ast.parse(source_code)
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.subheader("Complexity")
            v = CodeComplexityVisitor()
            v.visit(tree)
            st.json(v.report)
            
        with col2:
            st.subheader("Unused Imports")
            imp = ImportVisitor()
            imp.visit(tree)
            use = UsageVisitor()
            use.visit(tree)
            unused = imp.imported_names - use.used_names
            if unused: st.error(f"Unused: {', '.join(unused)}")
            else: st.success("All imports used")

        with col3:
            st.subheader("Dead Code")
            func = FunctionCallVisitor()
            func.visit(tree)
            dead = func.defined_functions - (func.called_functions | use.used_names)
            if dead: st.error(f"Dead functions: {', '.join(dead)}")
            else: st.success("No dead code")

    except Exception as e:
        st.error(f"Error: {e}")