# Onama: AI Foley Artist
**Project for HACKMESA 2.0 (24-hour hackathon, 35 teams), April 2026**

**Awards: Best Use of ElevenLabs**

Onama turns a silent video into one with a matching soundscape. Upload a clip, and Onama watches it, figures out what should be heard in each moment, generates those sounds with AI, and syncs them back onto the video.

Foley artists add everyday sounds like footsteps, doors and rain to film by hand. Onama automates that process.


## How It Works

```
Video upload → Segmentation → Gemini classification → ElevenLabs sound generation → Merge → Output video
```

1. **Segmentation** (`src/segmentation.py`): splits the video into short segments.
2. **Classification** (`src/classification.py`): sends each segment to Google Gemini, which returns the mood, a short summary and a sound label (for example, `footsteps` or `rain`) as JSON.
3. **Sound generation** (`src/sound_mapping.py`): turns each sound label into a text prompt and generates a matching sound effect with the ElevenLabs Sound Effects API.
4. **Merge** (`src/merge.py`): places each sound at its segment's start time, combines them into one audio track with MoviePy, and replaces the video's original audio.
5. **Web app** (`app.py`): a Streamlit interface for uploading a video, running the pipeline and downloading the result.

## Tech Stack

Python · Streamlit · Google Gemini API · ElevenLabs API · MoviePy · FFmpeg

## Run It Locally

1. Clone the repo and install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Set your API keys as environment variables:
   ```bash
   export GEMINI_API_KEY="your-gemini-key"
   export ELEVENLABS_API_KEY="your-elevenlabs-key"
   ```
3. Start the app:
   ```bash
   streamlit run app.py
   ```

The `Procfile` lets the app be deployed on platforms like Railway.

## Limitations & Future Work

- Sound labels from Gemini are mapped to a small set of preset prompts, so unfamiliar labels fall back to quiet room tone. Next step: build the ElevenLabs prompt straight from Gemini's summary.
- Each segment gets one sound, so overlapping sounds within a segment aren't captured yet.

## Team

Built at HACKMESA 2.0 by:
- **Ismar Gonzales**: video segmentation (`src/segmentation.py`)
- **Sanchita Modi**: scene classification with Gemini (`src/classification.py`)
- **Alanna Labian**: sound mapping and generation with ElevenLabs (`src/sound_mapping.py`)
- **Bryan Espinoza**: merging audio and video (`src/merge.py`)
