import streamlit as st
import requests
import pandas as pd

st.set_page_config(page_title="Data Visualization Agent", layout="wide")

API_URL = "http://127.0.0.1:8000"

st.title("📊 Data Visualization Agent")
st.markdown("---")

if "session_id" not in st.session_state:
    st.session_state["session_id"] = ""
if "columns" not in st.session_state:
    st.session_state["columns"] = []
if "messages" not in st.session_state:
    st.session_state["messages"] = []

with st.sidebar:
    st.header("1. Upload Data")
    uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])

    if uploaded_file is not None:
        if st.button("Upload & Analyze"):
            with st.spinner("Uploading and analyzing..."):
                try:
                    files = {"file": (uploaded_file.name, uploaded_file, "text/csv")}
                    response = requests.post(f"{API_URL}/upload", files=files)
                    
                    if response.status_code == 200:
                        data = response.json()
                        st.session_state["session_id"] = data["session_id"]
                        st.session_state["columns"] = data["columns"]
                        st.success(f"File '{data['session_id']}' uploaded successfully!")
                    else:
                        st.error(f"Error: {response.text}")
                except Exception as e:
                    st.error(f"Connection Error: {e}")

    if st.session_state["session_id"]:
        st.info(f"📂 **Active File:** {st.session_state['session_id']}")
        with st.expander("👀 View Columns"):
            st.write(st.session_state["columns"])

st.header("2. Ask your Data")

for msg in st.session_state["messages"]:
    with st.chat_message(msg["role"]):
        if msg["type"] == "text":
            st.markdown(msg["content"])
        elif msg["type"] == "image":
            full_image_url = f"{API_URL}{msg['content']}"
            st.image(full_image_url, caption="Generated Chart", use_container_width=True)

if prompt := st.chat_input("Ask a question about your data (e.g., 'Plot sales by region')"):
    if not st.session_state["session_id"]:
        st.warning("Please upload a CSV file first!")
    else:
        st.session_state["messages"].append({"role": "user", "type": "text", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Thinking & Plotting..."):
                try:
                    payload = {
                        "session_id": st.session_state["session_id"],
                        "query": prompt
                    }
                    
                    response = requests.post(f"{API_URL}/chat", data=payload)
                    
                    if response.status_code == 200:
                        res_data = response.json()
                        
                        if res_data.get("type") == "image":
                            image_path = res_data["image_url"] 
                            full_url = f"{API_URL}{image_path}"
                            st.image(full_url, caption="Generated Visualization", use_container_width=True)
                            
                            st.session_state["messages"].append({"role": "assistant", "type": "image", "content": image_path})
                            if "answer" in res_data:
                                st.markdown(res_data["answer"])
                                st.session_state["messages"].append({"role": "assistant", "type": "text", "content": res_data["answer"]})
                                
                        else:
                            ans = res_data.get("answer", "No answer provided")
                            st.markdown(ans)
                            st.session_state["messages"].append({"role": "assistant", "type": "text", "content": ans})
                            
                    else:
                        st.error(f"API Error: {response.text}")
                        
                except Exception as e:
                    st.error(f"Failed to connect to backend: {e}")