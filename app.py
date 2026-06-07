import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="File Manager Pro",
    page_icon="📂",
    layout="wide"
)

# ---------- Custom CSS ----------
st.markdown("""
<style>
.main {
    background-color: #0E1117;
}

.title {
    text-align: center;
    font-size: 3rem;
    font-weight: bold;
    background: linear-gradient(90deg,#00C9FF,#92FE9D);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.subtitle {
    text-align: center;
    color: gray;
    margin-bottom: 20px;
}

.stButton>button {
    width: 100%;
    border-radius: 10px;
    height: 3em;
    font-weight: bold;
}

.card {
    padding: 20px;
    border-radius: 15px;
    background-color: #161B22;
}
</style>
""", unsafe_allow_html=True)

# ---------- Header ----------
st.markdown('<p class="title">📂 File Manager Pro</p>',
            unsafe_allow_html=True)

st.markdown(
    '<p class="subtitle">Create, Read, Update and Delete Files with Ease</p>',
    unsafe_allow_html=True
)

# ---------- Sidebar ----------
operation = st.sidebar.radio(
    "Choose Operation",
    ["Create File", "Read File", "Update File", "Delete File"]
)

# ---------- Create ----------
if operation == "Create File":

    st.subheader("📄 Create New File")

    file_name = st.text_input("File Name")
    content = st.text_area("Content", height=250)

    if st.button("Create File"):

        if Path(file_name).exists():
            st.error("File already exists!")
        else:
            with open(file_name, "w", encoding="utf-8") as f:
                f.write(content)

            st.success("File created successfully!")

# ---------- Read ----------
elif operation == "Read File":

    st.subheader("📖 Read File")

    file_name = st.text_input("File Name")

    if st.button("Read File"):

        if not Path(file_name).exists():
            st.error("File does not exist!")
        else:
            with open(file_name, "r", encoding="utf-8") as f:
                data = f.read()

            st.success("File loaded successfully!")
            st.code(data)

# ---------- Update ----------
elif operation == "Update File":

    st.subheader("✏️ Update File")

    file_name = st.text_input("File Name")

    update_type = st.selectbox(
        "Update Method",
        ["Append", "Overwrite", "Rename"]
    )

    if update_type in ["Append", "Overwrite"]:
        content = st.text_area("Content", height=250)

    if update_type == "Rename":
        new_name = st.text_input("New File Name")

    if st.button("Update File"):

        if not Path(file_name).exists():
            st.error("File does not exist!")

        else:

            if update_type == "Append":

                with open(file_name, "a", encoding="utf-8") as f:
                    f.write(content)

                st.success("Content appended successfully!")

            elif update_type == "Overwrite":

                with open(file_name, "w", encoding="utf-8") as f:
                    f.write(content)

                st.success("File overwritten successfully!")

            elif update_type == "Rename":

                Path(file_name).rename(new_name)

                st.success("File renamed successfully!")

# ---------- Delete ----------
elif operation == "Delete File":

    st.subheader("🗑️ Delete File")

    file_name = st.text_input("File Name")

    st.warning("This action cannot be undone.")

    if st.button("Delete File"):

        if not Path(file_name).exists():
            st.error("File does not exist!")

        else:
            Path(file_name).unlink()
            st.success("File deleted successfully!")

# ---------- Footer ----------
st.markdown("---")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Operations", "4")

with col2:
    st.metric("Framework", "Streamlit")

with col3:
    st.metric("Language", "Python")

# cd "C:\Users\Mahrab Khan\.vscode\Projects\filehandeling project"
# py -m streamlit run app.py
