import html
import pickle
import random
from pathlib import Path
from typing import List, Tuple

import requests
import streamlit as st


API_URL = "https://song-recommanding-system.onrender.com".rstrip("/")
FALLBACK_ART = "https://images.unsplash.com/photo-1511671782779-c97d3d27a1d4?w=800&auto=format&fit=crop&q=85"

st.set_page_config(
    page_title="VibeSync · Find your next favorite",
    page_icon="🎧",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');
    :root { --ink:#f5f3ef; --muted:#a6a29f; --lime:#c8f169; --panel:#151714; --line:rgba(255,255,255,.09); }
    html, body, [class*="css"] { font-family:'DM Sans',sans-serif; }
    .stApp { background: radial-gradient(ellipse at 8% 0%,rgba(136,173,72,.15),transparent 35%), #0d0f0d; color:var(--ink); }
    [data-testid="stHeader"] { background:transparent; }
    [data-testid="stAppViewContainer"] > .main .block-container { max-width:1180px; padding:2rem 2.3rem 3rem; }
    h1,h2,h3 { font-family:'Space Grotesk',sans-serif !important; letter-spacing:-.04em; }
    .brand-row { display:flex; align-items:center; justify-content:space-between; margin-bottom:3rem; }
    .brand { font-family:'Space Grotesk',sans-serif; font-size:1.1rem; font-weight:700; letter-spacing:-.04em; }
    .brand-mark { color:var(--lime); }
    .top-note { color:#94978e; font-size:.82rem; }
    .eyebrow { color:var(--lime); text-transform:uppercase; letter-spacing:.16em; font-size:.72rem; font-weight:700; }
    .hero-title { font-family:'Space Grotesk',sans-serif; font-size:clamp(2.6rem,6vw,5rem); line-height:.98; font-weight:600; letter-spacing:-.075em; margin:.75rem 0 1rem; color:#f8f7f3; }
    .hero-title span { color:var(--lime); }
    .hero-copy { max-width:570px; color:#aaa9a2; font-size:1.05rem; line-height:1.65; margin-bottom:2rem; }
    .section-label { font-size:.78rem; font-weight:700; color:#b8b9b1; letter-spacing:.08em; text-transform:uppercase; margin:1rem 0 .6rem; }
    .result-head { display:flex; align-items:end; justify-content:space-between; gap:1rem; margin:2rem 0 1rem; }
    .result-head h2 { margin:0; font-size:1.8rem; }
    .result-sub { color:#989b92; font-size:.88rem; }
    .source-card { background:linear-gradient(110deg,rgba(200,241,105,.12),rgba(24,29,20,.94) 52%,rgba(18,20,18,.95)); border:1px solid rgba(200,241,105,.22); border-radius:22px; padding:1.2rem; margin:1.3rem 0 1.7rem; }
    .source-kicker { font-size:.72rem; color:var(--lime); text-transform:uppercase; letter-spacing:.14em; font-weight:700; }
    .source-title { font-family:'Space Grotesk',sans-serif; font-size:1.6rem; font-weight:600; letter-spacing:-.05em; color:#fff; margin:.4rem 0 .2rem; }
    .source-meta { color:#aaa99f; font-size:.9rem; }
    .track-card { background:linear-gradient(160deg,#191c17,#121411); border:1px solid var(--line); border-radius:19px; padding:12px; height:100%; transition:transform .2s ease,border-color .2s ease,box-shadow .2s ease; }
    .track-card:hover { transform:translateY(-4px); border-color:rgba(200,241,105,.4); box-shadow:0 16px 38px rgba(0,0,0,.24); }
    .track-card img { display:block; width:100%; aspect-ratio:1/1; object-fit:cover; border-radius:12px; background:#252820; transition:transform .35s ease; }
    .track-card:hover img { transform:scale(1.025); }
    .track-labels { display:flex; justify-content:space-between; gap:8px; align-items:center; margin-top:12px; }
    .language { color:#d8e0ce; font-size:.7rem; text-transform:uppercase; letter-spacing:.1em; }
    .score { color:var(--lime); background:rgba(200,241,105,.1); border:1px solid rgba(200,241,105,.18); border-radius:999px; padding:4px 8px; font-size:.72rem; font-weight:700; }
    .track-title { color:#f7f6f1; font-family:'Space Grotesk',sans-serif; font-size:1.02rem; font-weight:600; line-height:1.3; margin:.65rem 0 .25rem; min-height:2.55rem; }
    .track-artist { color:#9b9d94; font-size:.83rem; line-height:1.4; min-height:2.3rem; }
    .stButton > button { border-radius:12px; min-height:2.8rem; border:1px solid rgba(255,255,255,.12); font-weight:600; transition:all .18s ease; }
    .stButton > button:hover { border-color:var(--lime); color:var(--lime); transform:translateY(-1px); }
    .stButton > button:focus-visible { outline:2px solid var(--lime); outline-offset:3px; }
    button[kind="primary"] { background:var(--lime) !important; color:#17200d !important; border:0 !important; }
    button[kind="primary"]:hover { background:#d8fa8e !important; box-shadow:0 8px 22px rgba(200,241,105,.18); }
    [data-testid="stTextInput"] input, [data-testid="stSelectbox"] div[data-baseweb="select"] > div { background:#171a16; border-color:rgba(255,255,255,.12); border-radius:12px; }
    [data-testid="stSlider"] [role="slider"] { background:var(--lime); }
    [data-testid="stAudio"] { margin-top:.5rem; }
    hr { border-color:rgba(255,255,255,.08); }
    .empty-state { border:1px dashed rgba(255,255,255,.16); border-radius:20px; padding:2.3rem; text-align:center; color:#aaa99f; }
    @media(max-width:700px) { [data-testid="stAppViewContainer"] > .main .block-container { padding:1.2rem 1rem 2rem; } .brand-row { margin-bottom:2rem; } }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_data(show_spinner=False)
def get_all_dataset_songs() -> List[str]:
    try:
        data_path = Path(__file__).parent / "model" / "indian_songs_dict.pkl"
        with data_path.open("rb") as file:
            data = pickle.load(file)
        raw_tracks = data.get("track_name", []) if isinstance(data, dict) else []
        values = list(raw_tracks.values()) if isinstance(raw_tracks, dict) else list(raw_tracks)
        return list(dict.fromkeys(str(song).strip() for song in values if song and str(song).strip()))
    except (OSError, ValueError, pickle.PickleError, TypeError):
        try:
            response = requests.get(f"{API_URL}/songs?limit=2000", timeout=2)
            response.raise_for_status()
            return [str(song).strip() for song in response.json().get("songs", []) if song]
        except requests.RequestException:
            return ["Tum Hi Ho", "Kesariya", "Channa Mereya", "Raataan Lambiyan", "Kadhal Anukkal", "Lover"]


def safe(value, fallback=""):
    return html.escape(str(value or fallback), quote=True)


@st.cache_data(show_spinner=False, ttl=300, max_entries=64)
def get_recommendations(song_name: str, count: int, language_filter: str) -> Tuple[int, dict]:
    response = requests.post(
        f"{API_URL}/recommend",
        json={
            "song_name": song_name,
            "num_recommendations": count,
            "language_filter": language_filter,
        },
        timeout=15,
    )
    return response.status_code, response.json()


all_songs = get_all_dataset_songs()
trending = ["Kesariya", "Tum Hi Ho", "Channa Mereya", "Raataan Lambiyan", "Kadhal Anukkal"]
language_options = ["All Languages", "Hindi Only", "Tamil Only", "Punjabi Only", "Same as Matched Song"]
language_map = {"All Languages": "All", "Hindi Only": "Hindi", "Tamil Only": "Tamil", "Punjabi Only": "Punjabi", "Same as Matched Song": "Same as Matched Song"}


def surprise_me():
    song = random.choice(all_songs)
    st.session_state.query = song
    st.session_state.active_search = {
        "query": song,
        "language": st.session_state.get("language_filter", language_options[0]),
        "count": st.session_state.get("recommendation_count", 6),
    }


def set_query(song: str):
    st.session_state.query = song


def explore_song(song: str):
    active_search = st.session_state.get("active_search")
    if active_search:
        st.session_state.query = song
        st.session_state.active_search = {**active_search, "query": song}


st.markdown(
    '<div class="brand-row"><div class="brand"><span class="brand-mark">◉</span> VIBESYNC</div><div class="top-note">A little closer to your next favorite&nbsp; · &nbsp;INDIA</div></div>',
    unsafe_allow_html=True,
)

if "query" not in st.session_state:
    st.session_state.query = ""
if "saved_tracks" not in st.session_state:
    st.session_state.saved_tracks = set()

st.markdown('<div class="eyebrow">Your soundtrack, rediscovered</div>', unsafe_allow_html=True)
st.markdown('<div class="hero-title">Find the song<br>that <span>feels right.</span></div>', unsafe_allow_html=True)
st.markdown('<div class="hero-copy">Start with a track you love. VibeSync finds songs with a similar sound, then gives you a preview so you can follow the feeling.</div>', unsafe_allow_html=True)

st.markdown('<div class="section-label">Pick a place to start</div>', unsafe_allow_html=True)
chip_cols = st.columns(len(trending))
for col, song in zip(chip_cols, trending):
    if col.button(song, key=f"quick_{song}", use_container_width=True):
        st.session_state.query = song

left, right, surprise_col = st.columns([4, 1.25, 1.1])
with left:
    query = st.text_input("Search a song", key="query", placeholder="Try “Tum Hi Ho”, “Kesariya”…", label_visibility="collapsed")
with right:
    search_clicked = st.button("Find my vibe  →", type="primary", use_container_width=True)
with surprise_col:
    st.button("Surprise me", help="Pick a song from the library and find its vibe", on_click=surprise_me, disabled=not all_songs)

with st.expander("Tune your recommendations", expanded=False):
    filter_col, count_col = st.columns([2, 1])
    with filter_col:
        language_filter = st.selectbox("Language", language_options, index=0, key="language_filter")
    with count_col:
        num_recs = st.slider("Recommendations", 3, 8, 6, key="recommendation_count")
    if all_songs:
        selected_song = st.selectbox("Or browse the song library", options=["Choose a track…"] + all_songs, index=0, key="library_song")
        if selected_song != "Choose a track…":
            st.button("Use selected track", key="use_library_track", on_click=set_query, args=(selected_song,))

if query.strip() and len(query.strip()) >= 2 and all_songs:
    matches = [song for song in all_songs if query.strip().casefold() in song.casefold()][:5]
    if matches and not any(song.casefold() == query.strip().casefold() for song in matches):
        st.caption("Quick matches")
        match_cols = st.columns(min(5, len(matches)))
        for col, song in zip(match_cols, matches):
            col.button(song[:34], key=f"match_{song}", use_container_width=True, on_click=set_query, args=(song,))

if search_clicked and query.strip():
    st.session_state.active_search = {
        "query": query.strip(),
        "language": language_filter,
        "count": num_recs,
    }

active_search = st.session_state.get("active_search")
if active_search:
    st.markdown("---")
    with st.spinner("Finding tracks with a similar feel…"):
        try:
            status_code, data = get_recommendations(
                active_search["query"],
                active_search["count"],
                language_map[active_search["language"]],
            )
            if status_code == 200:
                matched = data.get("matched_song", {})
                recommendations = data.get("recommendations", [])
                raw_art = matched.get("artwork_url") or FALLBACK_ART
                title = safe(matched.get("song_name"), active_search["query"])
                artist = safe(matched.get("artist"), "Artist unavailable")
                album = safe(matched.get("album_name"), "Single / Album")
                lang = safe(matched.get("language"), "Hindi")
                source_col, preview_col = st.columns([1, 2.5])
                with source_col:
                    st.image(raw_art, use_container_width=True)
                with preview_col:
                    st.markdown(f'<div class="source-card"><div class="source-kicker">Your starting track · {lang}</div><div class="source-title">{title}</div><div class="source-meta">{artist} &nbsp;·&nbsp; {album}</div></div>', unsafe_allow_html=True)
                    if matched.get("preview_url"):
                        st.audio(matched["preview_url"])

                st.markdown(f'<div class="result-head"><div><div class="eyebrow">Made for your ears</div><h2>Follow that feeling.</h2></div><div class="result-sub">{len(recommendations)} similar tracks · {safe(active_search["language"])}</div></div>', unsafe_allow_html=True)
                if not recommendations:
                    st.info("No tracks match that language filter yet. Try All Languages to explore more.")
                else:
                    for start in range(0, len(recommendations), 3):
                        row = st.columns(3, gap="medium")
                        for offset, rec in enumerate(recommendations[start:start + 3]):
                            index = start + offset
                            with row[offset]:
                                artwork = safe(rec.get("artwork_url"), FALLBACK_ART)
                                rec_title = safe(rec.get("song_name"), "Untitled track")
                                rec_artist = safe(rec.get("artist"), "Artist unavailable")
                                rec_lang = safe(rec.get("language"), "Music")
                                score = safe(rec.get("match_percentage"), "—")
                                st.markdown(f'<div class="track-card"><img src="{artwork}" alt="Album artwork"><div class="track-labels"><span class="language">{rec_lang}</span><span class="score">{score} match</span></div><div class="track-title">{index + 1:02d} &nbsp; {rec_title}</div><div class="track-artist">{rec_artist}</div></div>', unsafe_allow_html=True)
                                if rec.get("preview_url"):
                                    st.audio(rec["preview_url"])
                                else:
                                    st.caption("Preview unavailable")
                                track_id = f"{rec.get('song_name')} — {rec.get('artist')}"
                                action_cols = st.columns(2)
                                with action_cols[0]:
                                    if st.button("♥  Saved" if track_id in st.session_state.saved_tracks else "♡  Save track", key=f"save_{index}_{rec.get('song_name')}", use_container_width=True):
                                        if track_id in st.session_state.saved_tracks:
                                            st.session_state.saved_tracks.remove(track_id)
                                        else:
                                            st.session_state.saved_tracks.add(track_id)
                                        st.rerun()
                                with action_cols[1]:
                                    next_query = str(rec.get("song_name") or "").strip()
                                    st.button("Explore vibe", key=f"explore_{index}_{rec.get('song_name')}", help="Find songs similar to this track", on_click=explore_song, args=(next_query,))
                if st.session_state.saved_tracks:
                    with st.expander(f"Your saved tracks · {len(st.session_state.saved_tracks)}"):
                        for saved_index, track in enumerate(sorted(st.session_state.saved_tracks)):
                            saved_col, remove_col = st.columns([5, 1])
                            saved_col.write(f"♡  {track}")
                            if remove_col.button("Remove", key=f"remove_saved_{saved_index}"):
                                st.session_state.saved_tracks.remove(track)
                                st.rerun()
            elif status_code == 404:
                detail = data.get("detail", {})
                default_message = f"We couldn't find “{active_search['query']}”. Try a different spelling or choose a quick match above."
                if isinstance(detail, dict):
                    message = detail.get("message", default_message)
                    suggestions = detail.get("suggestions", [])
                else:
                    message = str(detail) if detail else default_message
                    suggestions = []
                st.warning(message)
                if suggestions:
                    st.markdown("**Maybe you meant…**")
                    suggestion_cols = st.columns(min(5, len(suggestions)))
                    for col, suggestion in zip(suggestion_cols, suggestions):
                        suggestion = str(suggestion)
                        col.button(suggestion, key=f"not_found_{suggestion}", use_container_width=True, on_click=explore_song, args=(suggestion,))
            else:
                st.error(f"The recommendation service returned an error ({status_code}).")
        except requests.ConnectionError:
            st.error("VibeSync can’t reach the recommendation service. Start the API with `uvicorn main:app --reload`, then try again.")
        except requests.Timeout:
            st.error("The recommendation service took too long to respond. Please try again.")
        except requests.RequestException as exc:
            st.error(f"The recommendation request failed: {exc}")
else:
    st.markdown('<div class="empty-state"><div style="font-size:1.8rem;margin-bottom:.5rem">♫</div><strong>Your next repeat-worthy track is out there.</strong><br>Choose a quick pick or search for a song to get started.</div>', unsafe_allow_html=True)

st.markdown("---")
st.caption("VibeSync · Indian music discovery powered by acoustic similarity")
