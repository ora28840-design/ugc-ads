import streamlit as st
import subprocess
import google.generativeai as genai
import os

st.set_page_config(page_title="UGC Ad Maker", layout="wide")
st.title("🎬 Viral UGC Ad Maker")

# Sidebar for API Key
api_key = st.sidebar.text_input("Enter Gemini API Key", type="password")

if not api_key:
    st.warning("👈 Please enter your Gemini API Key in the sidebar to start.")

uploaded_file = st.file_uploader("Upload Product Video (e.g. jack.mp4)", type=['mp4', 'mov', 'avi'])

if uploaded_file and api_key:
    genai.configure(api_key=api_key)
    
    with open("input.mp4", "wb") as f:
        f.write(uploaded_file.getbuffer())
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Original Video")
        st.video("input.mp4")

    if st.button("Generate UGC Ad & Clean Video"):
        with st.spinner("Processing..."):
            # FFmpeg: Purge metadata to make it 'original'
            output = "clean_ad.mp4"
            subprocess.run(['ffmpeg', '-i', 'input.mp4', '-map_metadata', '-1', '-c', 'copy', '-y', output])
            
            # Gemini AI: Generate Script
            model = genai.GenerativeModel('gemini-pro')
            prompt = "Write a high-converting English UGC ad description for this product video. Include a hook, benefits, and a CTA."
            response = model.generate_content(prompt)
            
            with col2:
                st.subheader("UGC Result")
                st.write("🔥 *Viral Script:*")
                st.write(response.text)
                st.video(output)
                with open(output, "rb") as file:
                    st.download_button("📥 Download Clean Video", file, "ugc_ad.mp4")
