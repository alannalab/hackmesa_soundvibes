#merge
import os
from moviepy import VideoFileClip, AudioFileClip, CompositeAudioClip
"""print("Script started")

from moviepy import VideoFileClip, AudioFileClip, CompositeAudioClip

def merge_video_audio(video_path, segments, audio_map, output_path="output/final_output.mp4"):
    print("Loading video...")
    video = VideoFileClip(video_path)
    print("Video duration:", video.duration)
    print("Original video audio:", video.audio)

    audio_clips = []

    for seg in segments:
        seg_id = seg["segment_id"]
        start_time = seg["start"]
        end_time = seg["end"]
        duration = end_time - start_time

        print(f"\nProcessing segment {seg_id}: start={start_time}, end={end_time}, duration={duration}")

        audio_entry = next((a for a in audio_map if a["segment_id"] == seg_id), None)
        if audio_entry is None:
            print(f"No audio found for segment {seg_id}")
            continue

        audio_file = audio_entry["audio_file"]
        print(f"Loading audio file: {audio_file}")

        audio = AudioFileClip(audio_file)
        print("Audio duration before trim:", audio.duration)

        if audio.duration > duration:
            audio = audio.subclipped(0, duration)

        audio = audio.with_start(start_time)
        audio_clips.append(audio)

    if not audio_clips:
        raise ValueError("No audio clips were loaded.")

    final_audio = CompositeAudioClip(audio_clips)
    print("Final audio duration:", final_audio.duration)

    # Explicitly replace whatever audio was in the original video
    final_video = video.without_audio().with_audio(final_audio)

    print("Writing final video...")
    final_video.write_videofile(
        output_path,
        codec="libx264",
        audio_codec="aac",
        fps=video.fps
    )

    print(f"Done! Saved to {output_path}")

    video.close()
    final_audio.close()
    for clip in audio_clips:
        clip.close()

segments = [
    {"segment_id": 0, "start": 0.0, "end": 1.0},
    {"segment_id": 1, "start": 1.0, "end": 2.0},
]

audio_map = [
    {"segment_id": 0, "audio_file": "audio/sound1.mp3"},
    {"segment_id": 1, "audio_file": "audio/sound2.mp3"},
]

merge_video_audio("input.mp4", segments, audio_map)"""


print("Script started")

import os
from moviepy import VideoFileClip, AudioFileClip, CompositeAudioClip
from src.sound_mapping import map_sounds

def merge_video_audio(video_path, segments, audio_map, output_path="output/final_output_v2.mp4"):
    print("Loading video...")

    # --- ADD THIS BLOCK HERE ---
    output_dir = os.path.dirname(output_path)
    if output_dir and not os.path.exists(output_dir):
        print(f"Creating directory: {output_dir}")
        os.makedirs(output_dir, exist_ok=True)
    # ---------------------------

    video = VideoFileClip(video_path)
    print("Video duration:", video.duration)
    print("Original video audio:", video.audio)

    audio_clips = []

    for seg in segments:
        seg_id = seg["segment_id"]
        start_time = seg["start"]
        end_time = seg["end"]
        duration = end_time - start_time

        print(f"\nProcessing segment {seg_id}: start={start_time}, end={end_time}, duration={duration}")

        audio_entry = next((a for a in audio_map if a["segment_id"] == seg_id), None)
        if audio_entry is None:
            print(f"No audio found for segment {seg_id}")
            continue

        audio_file = audio_entry["audio_file"]
        if audio_file is None:
            print(f"Audio generation failed for segment {seg_id}")
            continue

        if not os.path.exists(audio_file):
            print(f"Missing audio file: {audio_file}")
            continue

        print(f"Loading audio file: {audio_file}")

        audio = AudioFileClip(audio_file)
        print("Audio duration before trim:", audio.duration)

        audio = audio.with_volume_scaled(2.0)

        if audio.duration > duration:
            audio = audio.subclipped(0, duration)

        audio = audio.with_start(start_time)
        audio_clips.append(audio)

    if not audio_clips:
        raise ValueError("No audio clips were loaded.")

    final_audio = CompositeAudioClip(audio_clips)
    print("Final audio duration:", final_audio.duration)

    final_video = video.without_audio().with_audio(final_audio)

    print("Writing final video...")
    final_video.write_videofile(
        output_path,
        codec="libx264",
        audio_codec="aac",
        fps=video.fps
    )

    print(f"Done! Saved to {output_path}")

    video.close()
    final_audio.close()
    for clip in audio_clips:
        clip.close()


# segments = [
#     {"segment_id": 0, "start": 0.0, "end": 1.0},
#     {"segment_id": 1, "start": 1.0, "end": 2.0},
# ]

# test_classifications = [
#     {"segment_id": 0, "sound_label": "rain"},
#     {"segment_id": 1, "sound_label": "footsteps"},
# ]

# # Generate new audio from Step 3
# audio_map = map_sounds(classify_segments("sample_video.mp4", segments))
# print("Generated audio map:", audio_map)

# # Optional: delete old output so you don't confuse files
# old_output = "output/final_output_v2.mp4"
# if os.path.exists(old_output):
#     os.remove(old_output)
#     print(f"Deleted old file: {old_output}")

# merge_video_audio("sample_video.mp4", segments, audio_map, output_path=old_output)
