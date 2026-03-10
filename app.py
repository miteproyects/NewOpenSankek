import streamlit as st
import plotly.graph_objects as go
import pandas as pd
import json
import io
import base64
from plotly.io import to_image
import plotly.express as px  # For some utils if needed

st.set_page_config(page_title="NewOpenSankey", page_icon="🔗", layout="wide")

@st.cache_data
def load_example(file_path):
    with open(file_path, 'r') as f:
        data = json.load(f)
    nodes = pd.DataFrame(data['nodes'])
    links = pd.DataFrame(data['links'])
    return nodes, links

def df_to_sankey(nodes_df, links_df):
    if nodes_df.empty or links_df.empty:
        return go.Figure()
    
    # Assign node indices
    node_ids = nodes_df['label'].tolist()
    label_to_idx = {label: idx for idx, label in enumerate(node_ids)}
    
    source_idx = [label_to_idx.get(src, 0) for src in links_df['source']]
    target_idx = [label_to_idx.get(tgt, 0) for tgt in links_df['target']]
    
    fig = go.Figure(data=[go.Sankey(
        node=dict(
            pad=15,
            thickness=20,
            line=dict(color="black", width=0.5),
            label=nodes_df['label'],
            color=nodes_df.get('color', ['#636EFA'] * len(nodes_df)),
            customdata=nodes_df.get('group', nodes_df['label']),
            hovertemplate='%{customdata}<br />%{label}<extra></extra>'
        ),
        link=dict(
            source=source_idx,
            target=target_idx,
            value=links_df['value'],
            color='rgba(0,0,0,0.1)',
            hovertemplate='%{source.label} → %{target.label}<br />Value: %{value:.2f}<extra></extra>'
        )
    )])
    
    fig.update_layout(title_text="Financial Sankey Diagram", font_size=10)
    return fig

def download_button(fig, fmt='png', label='Download'):
    if fmt == 'png':
        img_bytes = to_image(fig, format='png', engine='kaleido', width=1200, height=800)
    elif fmt == 'svg':
        img_bytes = to_image(fig, format='svg', engine='kaleido', width=1200, height=800)
    elif fmt == 'html':
        img_bytes = fig.to_html().encode()
        fmt = 'html'
    else:  # json
        data = {
            'nodes': st.session_state.nodes_df.to_dict('records'),
            'links': st.session_state.links_df.to_dict('records')
        }
        img_bytes = json.dumps(data).encode()
        fmt = 'json'
    
    b64 = base64.b64encode(img_bytes).decode()
    href = f'<a href="data:application/{fmt};base64,{b64}" download="sankey.{fmt}">📥 {label}</a>'
    st.markdown(href, unsafe_allow_html=True)

st.title("🔗 NewOpenSankey - Financial Sankey Diagram Generator")
st.markdown("Create, edit, and export interactive Sankey diagrams for financial flows, budgets, investments, etc.")

# Session state
if 'nodes_df' not in st.session_state:
    st.session_state.nodes_df = pd.DataFrame(columns=['label', 'color', 'group'])
if 'links_df' not in st.session_state:
    st.session_state.links_df = pd.DataFrame(columns=['source', 'target', 'value'])

# Sidebar
with st.sidebar:
    st.header("📁 Data")
    example = st.selectbox("Load Example", ["None", "Finance", "Energy"])
    if example != "None":
        if example == "Finance":
            nodes, links = load_example("examples/finance.json")
        else:
            # Assume energy.json similar structure
            nodes, links = load_example("examples/energy.json")
        st.session_state.nodes_df = nodes
        st.session_state.links_df = links
        st.rerun()
    
    uploaded_file = st.file_uploader("Or upload JSON/CSV", type=['json', 'csv'])
    if uploaded_file:
        if uploaded_file.name.endswith('.json'):
            data = json.load(uploaded_file)
            st.session_state.nodes_df = pd.DataFrame(data['nodes'])
            st.session_state.links_df = pd.DataFrame(data['links'])
        else:  # CSV - assume first rows nodes, rest links or multi-file
            df = pd.read_csv(uploaded_file)
            # Simple: assume cols source,target,value for links, add dummy nodes
            st.session_state.links_df = df[['source', 'target', 'value']]
            unique_nodes = pd.concat([st.session_state.links_df['source'], st.session_state.links_df['target']]).unique()
            st.session_state.nodes_df = pd.DataFrame({'label': unique_nodes})
        st.rerun()
    
    theme = st.selectbox("Theme", ["Light", "Dark"])
    if theme == "Dark":
        st.markdown("""
        <style>
        .stApp { background-color: #0e1117; color: white; }
        </style>
        """, unsafe_allow_html=True)

# Tabs
tab1, tab2, tab3 = st.tabs(["📊 Preview", "🎛️ Nodes", "🔗 Links"])

with tab1:
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        if st.button("➕ Add Random Node"):
            new_node = f"Node{len(st.session_state.nodes_df)+1}"
            st.session_state.nodes_df.loc[len(st.session_state.nodes_df)] = [new_node, "#FF6B6B", new_node]
            st.rerun()
    with col2:
        if st.button("➕ Add Random Link"):
            if not st.session_state.nodes_df.empty:
                src = st.session_state.nodes_df['label'].iloc[0]
                tgt = st.session_state.nodes_df['label'].iloc[-1] if len(st.session_state.nodes_df)>1 else src
                st.session_state.links_df.loc[len(st.session_state.links_df)] = [src, tgt, 10.0]
                st.rerun()
    with col3:
        if st.button("🗑️ Clear All"):
            st.session_state.nodes_df = pd.DataFrame(columns=['label', 'color', 'group'])
            st.session_state.links_df = pd.DataFrame(columns=['source', 'target', 'value'])
            st.rerun()
    with col4:
        st.info(f"Nodes: {len(st.session_state.nodes_df)} | Links: {len(st.session_state.links_df)}")
    
    fig = df_to_sankey(st.session_state.nodes_df, st.session_state.links_df)
    st.plotly_chart(fig, use_container_width=True)
    
    st.subheader("Export")
    col_exp1, col_exp2, col_exp3, col_exp4 = st.columns(4)
    with col_exp1: download_button(fig, 'png', 'PNG')
    with col_exp2: download_button(fig, 'svg', 'SVG')
    with col_exp3: download_button(fig, 'html', 'HTML')
    with col_exp4: download_button(fig, 'json', 'JSON')

with tab2:
    st.subheader("Nodes Editor")
    if not st.session_state.nodes_df.empty:
        edited_nodes = st.data_editor(st.session_state.nodes_df, num_rows="dynamic", use_container_width=True)
        st.session_state.nodes_df = edited_nodes
    else:
        st.info("Add nodes via Preview tab or here.")
        new_nodes = st.data_editor(pd.DataFrame(columns=['label', 'color', 'group']), num_rows="dynamic")
        if not new_nodes.empty:
            st.session_state.nodes_df = pd.concat([st.session_state.nodes_df, new_nodes], ignore_index=True)

with tab3:
    st.subheader("Links Editor")
    if not st.session_state.nodes_df.empty:
        node_options = st.session_state.nodes_df['label'].tolist()
        edited_links = st.data_editor(st.session_state.links_df.assign(
            source_node=[node_options[0]], target_node=[node_options[0]] if node_options else []
        ), num_rows="dynamic", use_container_width=True)
        edited_links['source'] = edited_links['source_node']
        edited_links['target'] = edited_links['target_node']
        edited_links = edited_links[['source', 'target', 'value']]
        st.session_state.links_df = edited_links
    else:
        st.warning("Add nodes first!")

st.markdown("---")
st.caption("Built with Streamlit + Plotly. Edit freely, exports work offline.")