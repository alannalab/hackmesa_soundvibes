import os

# import directly from your current file/module
from src import (
    segmentation,
    classification,
    sound_mapping,
    merge
)


def run_pipeline(video_path):
    print("Starting full pipeline...")

    # make folders if they don't exist
    os.makedirs("segments", exist_ok=True)
    os.makedirs("audio", exist_ok=True)
    os.makedirs("output", exist_ok=True)

    # 1. segment video
    segments = segment_video(video_path, segment_length=2.0)
    print("Segments:", segments)

    # 2. classify segments
    classifications = classify_segments(video_path, segments)
    print("Classifications:", classifications)

    # 3. generate audio
    audio_map = map_sounds(classifications)
    print("Audio map:", audio_map)

    # 4. merge everything
    output_path = "output/final_output.mp4"
    merge_video_audio(video_path, segments, audio_map, output_path=output_path)

    print("Done. Output saved to:", output_path)

    return output_path
