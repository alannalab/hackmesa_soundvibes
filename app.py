#import variables from the main project
from classification_mapping_merge import segment_video
from classification_mapping_merge import classify_segments
from classification_mapping_merge import map_sounds
from classification_mapping_merge import merge_video_audio

import streamlit as st
import os
import shutil
from moviepy import VideoFileClip
# Import your functions from your logic files
# from segmentation import segment_video
# from classification import classify_segments
# from sound_mapping import map_sounds
# from merge import merge_video_audio

# --- UI CONFIG ---
st.set_page_config(page_title="SoundVibes AI", page_icon="🎬")
st.title("🎬 SoundVibes: AI Audio Generator")
st.markdown("Upload a video and let AI generate a matching soundscape.")

# --- HELPERS ---
def cleanup_dirs():
    """Removes old processing folders to save space on Railway."""
    for folder in ["segments", "audio", "output", "uploads"]:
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
    # Save the uploaded file
    os.makedirs("uploads", exist_ok=True)
    video_input_path = os.path.join("uploads", uploaded_file.name)
    with open(video_input_path, "wb") as f:
        f.write(uploaded_file.read())

    st.video(video_input_path)

    if st.button("🚀 Process Video"):
        with st.status("Processing... this may take a minute.", expanded=True) as status:
            try:
                # 1. Segmenting
                st.write("Step 1: Segmenting video...")
                segments = segment_video(video_input_path, segment_length=seg_length)
                
                # 2. Classifying
                st.write("Step 2: AI analyzing scenes...")
                classifications = classify_segments(video_input_path, segments)
                
                # 3. Mapping & Generating Sound
                st.write("Step 3: Generating AI soundscapes...")
                audio_map = map_sounds(classifications)
                
                # 4. Merging
                st.write("Step 4: Merging final output...")
                final_output = "output/final_result.mp4"
                merge_video_audio(video_input_path, segments, audio_map, output_path=final_output)
                
                status.update(label="Process Complete!", state="complete")

                # --- OUTPUT SECTION ---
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
