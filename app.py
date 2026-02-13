import streamlit as st
import os
# Corrected the import to point to the 'src' folder
from src.helper import voice_input, llm_model_object, text_to_speech

def main():
    st.set_page_config(page_title="Multilingual AI Assistant 🤖", page_icon="🤖")
    st.title("Multilingual AI Assistant 🤖")

    st.write("Ask anything, and I'll respond using AI and speech!")

    if st.button("Ask me anything"):
        with st.spinner("Listening... 🎤"):
            # Get voice input
            text = voice_input()
            
            # Filter out empty or very short accidental noises
            if not text or len(text.strip()) < 2:
                st.warning("No clear input detected. Please speak again.")
                return

            # Get AI response
            with st.spinner("Thinking... 🧠"):
                response = llm_model_object(text)

            # Convert to speech
            try:
                text_to_speech(response)
            except Exception as e:
                st.error(f"Error generating audio: {e}")
                return

            # Display response and audio player
            if os.path.exists("speech.mp3"):
                with open("speech.mp3", "rb") as audio_file:
                    audio_bytes = audio_file.read()

                st.subheader("AI Response:")
                st.write(response)
                st.audio(audio_bytes, format="audio/mp3")
                st.download_button(
                    label="Download Speech",
                    data=audio_bytes,
                    file_name="speech.mp3",
                    mime="audio/mp3"
                )

if __name__ == "__main__":
    main()