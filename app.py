def main() -> None:
    """The main function that runs the app."""
    st.set_page_config(page_title="Spotify Hit Predictor", page_icon="🎵", layout="wide")
    st.title("🎵 Hit Song Predictor")
    
    # Create two tabs
    tab1, tab2 = st.tabs(["🎯 The Predictor", "📖 Feature Guide (What do these numbers mean?)"])

    with tab1:
        st.markdown("Adjust the sliders, type exact numbers, or paste a Spotify track ID to auto-fill them.")
        
        # Check if all files exist before loading
        missing = [path for path in ARTIFACTS if not path.is_file()]
        if missing:
            st.error(f"Missing required file(s): {', '.join(str(p.name) for p in missing)}")
            st.stop()

        # Load model and data
        model, scaler, feature_names = load_model_bundle(MODEL_PATH.stat().st_mtime_ns, SCALER_PATH.stat().st_mtime_ns, FEATURES_PATH.stat().st_mtime_ns)
        tracks = load_tracks(DATA_PATH.stat().st_mtime_ns, tuple(feature_names))

        # Run the app
        user_input, predict_clicked = render_sidebar(tracks, feature_names)
        render_results(model, scaler, user_input, feature_names, predict_clicked)

    with tab2:
        st.markdown("### Don't know what 'Valence' or 'Acousticness' means?")
        st.markdown("If you are an independent artist, these data terms can be confusing. Use this guide to translate the numbers into musical terms so you know exactly how to adjust your song.")
        
        st.info("💡 **Tip:** Use the sliders below to see how a value translates into a real-world musical description.")
        
        col1, col2 = st.columns(2)
        
        with col1:
            with st.expander("🎸 Acousticness (0.0 to 1.0)"):
                st.write("How much of the song uses acoustic instruments (like unplugged guitars or pianos) vs electronic synthesizers.")
                ac_test = st.slider("Try Acousticness:", 0.0, 1.0, 0.5, key="ac_test")
                if ac_test < 0.3:
                    st.success("**Result:** This song is heavily electronic. (Like Afrobeats or EDM)")
                elif ac_test > 0.7:
                    st.warning("**Result:** This song is heavily acoustic. (Like an unplugged acoustic ballad)")

            with st.expander("😊 Valence (0.0 to 1.0)"):
                st.write("The musical positiveness. High valence sounds happy, cheerful, and euphoric. Low valence sounds sad, depressed, or angry.")
                val_test = st.slider("Try Valence:", 0.0, 1.0, 0.5, key="val_test")
                if val_test < 0.3:
                    st.error("**Result:** This is a sad or dark song.")
                elif val_test > 0.7:
                    st.success("**Result:** This is a happy, upbeat song.")

            with st.expander("💃 Danceability (0.0 to 1.0)"):
                st.write("How suitable a track is for dancing based on tempo, rhythm stability, and beat strength.")
                st.write("High danceability means the beat is very predictable and easy to move to (e.g., House music, Afrobeats). Low means it is complex and hard to dance to (e.g., Jazz).")

            with st.expander("⚡ Energy (0.0 to 1.0)"):
                st.write("A measure of intensity and activity. High energy feels fast, loud, and noisy (e.g., Rock, Techno). Low energy feels calm (e.g., Lo-fi).")

            with st.expander("⏱️ Tempo (BPM)"):
                st.write("Beats Per Minute. Most pop and Afrobeats hits sit between 100 and 120 BPM.")

        with col2:
            with st.expander("🎤 Speechiness (0.0 to 1.0)"):
                st.write("The presence of spoken words. Values above 0.66 are usually podcasts or rap. Values between 0.33 and 0.66 are rap music. Below 0.33 is standard singing.")
            
            with st.expander("🎹 Instrumentalness (0.0 to 1.0)"):
                st.write("Predicts whether a track contains no vocals. The closer to 1.0, the more likely the song is purely instrumental with no words.")

            with st.expander("🎺 Liveness (0.0 to 1.0)"):
                st.write("Detects the presence of an audience in the recording. Higher liveness means it is a live concert recording.")

            with st.expander("🔊 Loudness (dB)"):
                st.write("The overall loudness of a track in decibels. Values are typically between -60 and 0 dB. Modern pop hits are usually around -5 to -8 dB (louder).")

            with st.expander("⏳ Duration (ms)"):
                st.write("The length of the song in milliseconds. (1000 ms = 1 second). 180,000 ms = 3 minutes. Streaming data shows that shorter songs tend to perform better.")
                