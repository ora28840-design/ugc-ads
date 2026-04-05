import streamlit as st
import subprocess
import os

st.set_page_config(page_title="Video-to-Ad Converter", layout="wide")
st.title("📹 Video-to-Ad Converter")

st.info("Bas video upload karein aur usay ad-ready banayein.")

uploaded_file = st.file_uploader("Apni product video yahan upload karein", type=['mp4', 'mov'])

if uploaded_file:
    # Save uploaded file
    with open("input_video.mp4", "wb") as f:
        f.write(uploaded_file.getbuffer())
    
    st.video("input_video.mp4")

    if st.button("🚀 Convert to UGC Ad Now"):
        with st.spinner("Video ko process kiya ja raha hai..."):
            output_video = "ugc_final_ad.mp4"
            
            # Metadata remove karna aur format set karna
            cmd = [
                'ffmpeg', '-i', 'input_video.mp4',
                '-vf', 'scale=iw*1.1:-1,crop=iw/1.1:ih/1.1',
                '-map_metadata', '-1',
                '-c:v', 'libx264', '-preset', 'ultrafast',
                '-y', output_video
            ]
            
            try:
                subprocess.run(cmd, check=True)
                st.success("✅ Aapki Video Ad tyar hai!")
                
                # Download and Show Video
                with open(output_video, "rb") as video_file:
                    video_bytes = video_file.read()
                
                st.download_button(
                    label="📥 Download UGC Ad Video",
                    data=video_bytes,
                    file_name="my_new_ad.mp4",
                    mime="video/mp4"
                )
                st.video(video_bytes)
                
            except Exception as e:
                st.error(f"Error: {e}")
