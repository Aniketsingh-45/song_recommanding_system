# 🎵 VibeSync — Smart Indian Music Recommendation System

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.110%2B-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.30%2B-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)
![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=for-the-badge)

**An AI-driven music recommendation engine built with Scikit-Learn Cosine Similarity, FastAPI, and an interactive Streamlit experience.**
*Discover Indian music through acoustic similarity, smart song search, album artwork, and in-app audio previews.*

[🎧 Try VibeSync](https://vibe-sync-pro.streamlit.app/)

</div>

---

## 🌟 Key Features

### 🔍 1. Smart & Case-Insensitive Matching
- **Case Agnostic**: Search freely using `lowercase`, `UPPERCASE`, `Title Case`, or mixed casing (e.g. `tum hi ho`, `TUM HI HO`, `kesariya`, `badass`, `kadhal anukkal`).
- **Multi-Tier Search Engine**:
  1. Exact case-insensitive match
  2. Clean base title matching (automatically strips `(From ...)`, `- Remix`, `Mix`, `Lofi`)
  3. Prefix & substring search
  4. Typo-tolerant fuzzy matching (`difflib`)
- **Helpful Fallback**: If an unknown song is searched, the system recommends the closest matching songs from the dataset instead of showing blank errors.

### 📜 2. Real-Time Dataset Auto-Suggestions
- **Searchable Library**: Browse and select tracks from the song dataset.
- **Quick Picks and Matches**: Start with featured tracks or choose a matching song suggested as you type.
- **Surprise Me**: Pick a random track from the library and immediately explore its recommendations.

### 🎨 3. High-Definition Album Artwork & Audio Previews
- **Live Cover Art**: Concurrently fetches HD 600x600 album artwork for the matched song and every recommended song via Apple's public iTunes Search API.
- **30-Second In-App Playback**: Listen to audio preview samples directly inside each song card with built-in Streamlit audio players.
- **Faster Repeat Searches**: Reuses recent recommendation responses for five minutes to avoid repeating the same API request during UI interactions.

### 🌐 4. Multi-Language Detection & Filtering
- **Accurate Language Identification**: Distinguishes between **Hindi**, **Tamil**, **Punjabi**, and **Telugu** tracks using title markers and music artist signatures.
- **Language Filter Controls**:
  - `All Languages` (Cross-regional acoustic similarity)
  - `Hindi Only` (Restricts recommendations strictly to Hindi hits)
  - `Tamil Only` (Restricts recommendations to Tamil tracks)
  - `Punjabi Only`
  - `Same as Matched Song`

### 💎 5. Modern Spotify/Apple Music Dark Aesthetic
- A custom dark interface with an obsidian backdrop, lime accents, animated recommendation cards, and DM Sans / Space Grotesk typography.
- **Matched Song Hero Card**: Highlights the source song with album cover, artist, album name, and preview player.
- **Vibe Match Score**: Shows the similarity percentage for each recommendation.

### 💚 6. Interactive Discovery and Saved Tracks
- **Explore a Recommendation**: Use **Explore vibe** on any result to find tracks similar to it.
- **Save Favorites**: Save tracks while browsing, then remove them from the saved list when you change your mind. Saved tracks last for the current app session.
- **Tune Results**: Choose a language filter and the number of recommendations before searching.

---

## 🏗️ System Architecture

```mermaid
graph TD
    User([👤 User]) -->|Types song name| UI[🎨 Streamlit Frontend :8501]
    UI -->|Autocomplete & Filter| UI
    UI -->|POST /recommend| API[⚡ FastAPI Backend :8000]
    
    subgraph "FastAPI Engine"
        API --> MTM[Multi-Tier Song Matcher]
        MTM -->|Case-Insensitive & Fuzzy| DF[(📊 Indian Songs Dataset)]
        DF --> VEC[Acoustic Vectors: Energy, Danceability, Tempo, Valence]
        VEC --> CS[Cosine Similarity Matrix]
        CS --> DEDUP[Duplicate & Variant Filter]
        DEDUP --> LANG[Language Classifier & Filter]
    end
    
    LANG --> ITUNES[🍏 Apple iTunes Search API]
    ITUNES -->|HD 600x600 Artwork & 30s AAC Previews| API
    API -->|JSON with Track Info + Media| UI
    UI -->|Renders Hero Card & Interactive Song Grid| User
```

---

## 📁 Project Structure

```text
song_recommanding_system/
├── app.py                     # Streamlit frontend dashboard (Modern Dark UI)
├── main.py                    # FastAPI backend (Cosine similarity, matching & iTunes API)
├── requirements.txt           # Project dependencies & versions
├── README.md                  # Project documentation & setup guide
├── model/
│   ├── indian_songs_dict.pkl  # Processed dictionary of 13,400+ songs & audio features
│   └── scaled_features.pkl    # Pre-computed normalized feature vectors for similarity
└── csv/
    ├── song_recommanding.ipynb# Jupyter notebook with feature engineering & model training
    └── spotify_tracks.csv     # Raw Spotify dataset containing track metadata
```

---

## ⚙️ Installation & Setup

### Prerequisites
- **Python 3.10** or higher
- Virtual environment (recommended)

### 1. Clone or Open the Repository
```bash
cd song_recommanding_system
```

### 2. Set Up Virtual Environment
```bash
# Windows
python -m venv venv
.\venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

---

## 🚀 Running the Application

This project runs as a decoupled architecture: a **FastAPI backend** serving recommendations and a **Streamlit frontend** presenting the user interface.

### Step 1: Launch FastAPI Backend
Open a terminal and run:
```bash
uvicorn main:app --reload
```
*The API will start at: `http://127.0.0.1:8000`*  
*Interactive Swagger API Docs: `http://127.0.0.1:8000/docs`*

### Step 2: Launch Streamlit Web UI
Open a second terminal (with virtualenv activated) and run:
```bash
streamlit run app.py
```
*The web application will launch at: `http://localhost:8501`*

---

## 🔌 API Reference

### 1. Recommendation Endpoint
**`POST /recommend`**

#### Request Body:
```json
{
  "song_name": "tum hi ho",
  "num_recommendations": 5,
  "language_filter": "Hindi"
}
```

#### Response:
```json
{
  "status": "success",
  "matched_song": {
    "song_name": "Tum Hi Ho",
    "artist": "Arijit Singh",
    "language": "Hindi",
    "artwork_url": "https://is1-ssl.mzstatic.com/.../600x600bb.jpg",
    "preview_url": "https://audio-ssl.itunes.apple.com/.../preview.m4a",
    "album_name": "Aashiqui 2"
  },
  "recommendations": [
    {
      "song_name": "Maine Socha Ke Chura Loon",
      "artist": "Arijit Singh, Shreya Ghoshal",
      "language": "Hindi",
      "match_percentage": "100.0%",
      "artwork_url": "https://is1-ssl.mzstatic.com/.../600x600bb.jpg",
      "preview_url": "https://audio-ssl.itunes.apple.com/.../preview.m4a",
      "album_name": "Album Name"
    }
  ]
}
```

### 2. Auto-Suggestions Endpoint
**`GET /suggestions?q=tum&limit=5`**

#### Response:
```json
{
  "suggestions": [
    "Tum Tum (From \"Enemy - Tamil\")",
    "Tum Kya Mile - Low Fidelity",
    "Tum Hi Ho"
  ]
}
```

---

## 🧠 Recommendation Methodology

The recommender uses **Content-Based Filtering**:
1. **Audio Feature Extraction**: Songs are vectorized across acoustic characteristics:
   - `danceability` — Suitability for dancing
   - `energy` — Perceptual measure of intensity and activity
   - `acousticness` — Acoustic confidence score
   - `tempo` — Estimated beats per minute (BPM)
   - `valence` — Musical positiveness/mood
2. **Feature Scaling**: Audio vectors are normalized using Min-Max scaling.
3. **Cosine Similarity**: Measures angular distance between the target song vector and all dataset songs.
4. **Smart Filtering**: Removes variants of the source song (e.g. unplugged/remix versions of the same title) to ensure fresh, genuinely diverse recommendations.

---

## 🤝 Contributing & License
- Built for educational and demonstration purposes.
- Contributions, issues, and feature requests are welcome!
