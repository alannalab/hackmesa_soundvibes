import streamlit as st
import os
import shutil

from pipeline import run_pipeline
# --- UI CONFIG ---
st.set_page_config(page_title="Onama", page_icon="🎬")
st.title("🎬 Onama: AI Audio Generator")
st.markdown("Upload a video and let AI generate a matching soundscape.")

# --- HELPERS ---
def cleanup_dirs():
    """Removes old processing folders to save space on Railway."""
    for folder in ["segments", "audio", "output", "uploads", "temp"]:
        if os.path.exists(folder):
            shutil.rmtree(folder)
        os.makedirs(folder, exist_ok=True)

# --- SIDEBAR / SETTINGS ---
with st.sidebar:
    st.header("Settings")
    seg_length = st.slider("Segment Length (seconds)", 1.0, 5.0, 2.0)
    if st.button("Clear Cache/Files"):
        cleanup_dirs()
        st.success("Cleaned up!")

# --- MAIN INTERFACE ---
uploaded_file = st.file_uploader("Choose a video file...", type=["mp4", "mov", "avi"])

if uploaded_file is not None:
    os.makedirs("uploads", exist_ok=True)
    video_input_path = os.path.join("uploads", uploaded_file.name)

    with open(video_input_path, "wb") as f:
        f.write(uploaded_file.read())

    st.video(video_input_path)

    if st.button("🚀 Process Video"):
        with st.status("Processing... this may take a minute.", expanded=True) as status:
            try:
                st.write("Running full pipeline...")
                final_output = run_pipeline(video_input_path, segment_length=seg_length)

                status.update(label="Process Complete!", state="complete")

                st.divider()
                st.header("Final Result")
                st.video(final_output)

                with open(final_output, "rb") as file:
                    st.download_button(
                        label="Download Processed Video",
                        data=file,
                        file_name="soundvibes_output.mp4",
                        mime="video/mp4"
                    )

            except Exception as e:
                st.error(f"An error occurred: {e}")
                status.update(label="Process Failed", state="error")
