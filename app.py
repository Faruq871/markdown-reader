
import streamlit as st
import markdown
import streamlit.components.v1 as components

st.set_page_config(page_title="Markdown Reader", page_icon="📄", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono&display=swap');

.stApp { background: #ffffff; }
.block-container { max-width: 1100px; padding-top: 2rem; }
.markdown-body { color: #1f2328; font-family: Inter, sans-serif; font-size: 16px; line-height: 1.6; padding: 32px 40px; }
.markdown-body h1 { font-size: 2em; border-bottom: 1px solid #d1d9e0; padding-bottom: .3em; }
.markdown-body h2 { font-size: 1.5em; border-bottom: 1px solid #d1d9e0; padding-bottom: .3em; }
.markdown-body h3 { font-size: 1.25em; }
.markdown-body h1, .markdown-body h2, .markdown-body h3 { font-weight: 600; margin-top: 24px; margin-bottom: 16px; }
.markdown-body p, .markdown-body ul, .markdown-body ol, .markdown-body table, .markdown-body pre { margin-bottom: 16px; }
.markdown-body a { color: #0969da; text-decoration: none; }
.markdown-body a:hover { text-decoration: underline; }
.markdown-body img { max-width: 100%; height: auto; }
.markdown-body code, .markdown-body pre { font-family: 'JetBrains Mono', monospace; }
.markdown-body code { background: #eff1f3; padding: .2em .4em; border-radius: 5px; font-size: 85%; }
.markdown-body pre { background: #f6f8fa; padding: 16px; border-radius: 6px; overflow-x: auto; }
.markdown-body pre code { background: transparent; padding: 0; }
.markdown-body blockquote { border-left: 4px solid #d1d9e0; padding-left: 16px; color: #656d76; margin-left: 0; }
.markdown-body table { border-collapse: collapse; display: block; overflow-x: auto; }
.markdown-body th, .markdown-body td { border: 1px solid #d1d9e0; padding: 6px 13px; }
.markdown-body th { background: #f6f8fa; font-weight: 600; }
.markdown-body tr:nth-child(even) { background: #f6f8fa; }
.markdown-body hr { border: 0; border-top: 1px solid #d1d9e0; margin: 24px 0; }
.markdown-body li { margin: 4px 0; }
</style>
""", unsafe_allow_html=True)

st.title("Markdown Reader")
st.caption("A simple GitHub-style Markdown previewer.")

uploaded_file = st.file_uploader("Upload a Markdown file", type=["md"])

if uploaded_file:
    try:
        source = uploaded_file.getvalue().decode("utf-8-sig")
    except UnicodeDecodeError:
        st.error("Unable to read this file. Please use UTF-8 encoding.")
        st.stop()

    st.divider()

    col1, col2 = st.columns([3, 1])
    with col1:
        st.markdown(f"**📄 {uploaded_file.name}**")
    with col2:
        st.caption(f"{len(source.split())} words")

    preview_tab, source_tab = st.tabs(["Preview", "Raw Markdown"])

    html = markdown.markdown(source, extensions=["extra", "toc", "codehilite", "sane_lists"])

    with preview_tab:
        components.html(f"""
        <html>
        <head>
        <meta charset="UTF-8">
        <style>
        body {{ margin: 0; background: white; }}
        .markdown-body {{ max-width: 1012px; margin: auto; }}
        </style>
        </head>
        <body>
        <article class="markdown-body">{html}</article>
        </body>
        </html>
        """, height=850, scrolling=True)

    with source_tab:
        st.code(source, language="markdown", line_numbers=True)
        st.download_button("Download Markdown", source, uploaded_file.name, "text/markdown")

else:
    st.info("Upload a .md file to preview its contents.")
