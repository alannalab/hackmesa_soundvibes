import os

from classification_mapping_merge import (
    segmentation,
    classification,
    sound_mapping,
    merge,
)

def run_pipeline(video_path, segment_length=2.0):
    os.makedirs("segments", exist_ok=True)
    os.makedirs("audio", exist_ok=True)
    os.makedirs("output", exist_ok=True)

    segments = segmentation(video_path, segment_length=segment_length)
    classifications = classification(video_path, segments)
    audio_map = map_sounds(classifications)

    output_path = "output/final_result.mp4"
    merge(video_path, segments, audio_map, output_path=output_path)

    return output_path
