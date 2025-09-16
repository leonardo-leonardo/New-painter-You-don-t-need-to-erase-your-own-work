import streamlit as st
import plotly.graph_objects as go

# Page config
st.set_page_config(page_title="🎨 New painter-You don't need to erase your work!", layout="wide")

# App title
st.title("🎨 New painter-You don't need to erase your own work")

# Sidebar settings
st.sidebar.header("🛠 Canvas Settings")
bg_color = st.sidebar.color_picker("🖼 Background color", "#ffffff")
line_color = st.sidebar.color_picker("✏️ Line color", "#000000")
line_width = st.sidebar.slider("📏 Line width", 1, 10, 3)

# Create blank figure
fig = go.Figure()

# Set layout for canvas
fig.update_layout(
    xaxis=dict(showgrid=False, zeroline=False, visible=False, range=[0, 10]),
    yaxis=dict(showgrid=False, zeroline=False, visible=False, range=[0, 10]),
    plot_bgcolor=bg_color,
    height=600,
)

# Show the canvas with drawing tools enabled
st.plotly_chart(
    fig,
    use_container_width=True,
    config={
        "editable": True,
        "edits": {
            "shapePosition": True,
            "shapeSize": True,
            "annotationPosition": True,
        },
        "modeBarButtonsToAdd": [
            "drawline",
            "drawopenpath",
            "drawrect",
            "drawcircle",
            "eraseshape"
        ],
        "displayModeBar": True
    }
)

# Info message
st.info("✏️ Use the toolbar above the canvas to draw, erase, or add shapes.")
