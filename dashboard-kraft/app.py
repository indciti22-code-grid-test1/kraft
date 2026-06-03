import streamlit as st
import requests

# Configuration
GATEWAY_URL = "http://gateway:8080/mmlab/process"

st.title("Project Aryabhatt: Analytical Engine")

# Input Method Selection
input_method = st.radio("Choose input method:", ("Text", "Voice"))

# State variable to hold the data to be processed
data_to_process = None
is_audio = False

if input_method == "Text":
    transcript = st.text_area("Paste your transcript for analysis:")
    if st.button("Submit to MMLab"):
        data_to_process = {"text": transcript}
        is_audio = False
else:
    audio_file = st.file_uploader("Upload your interview recording:", type=['wav', 'mp3'])
    if audio_file is not None:
        st.audio(audio_file)
        if st.button("Submit Voice to MMLab"):
            # We prepare the file for the gateway
            data_to_process = {"file": audio_file.getvalue()}
            is_audio = True

# Processing and Display
if data_to_process:
    with st.spinner('Analyzing behavior...'):
        try:
            if is_audio:
                # Send file as multipart/form-data
                files = {"file": data_to_process["file"]}
                response = requests.post(f"{GATEWAY_URL}/audio", files=files)
            else:
                # Send as JSON
                response = requests.post(f"{GATEWAY_URL}/text", json=data_to_process)
            
            result = response.json()
            st.success("Analysis Complete")
            
            # Display Results
            st.write("Concepts/Entities:")
            st.json(result.get("entities", []))
            
            if "table" in result:
                st.table(result["table"])
                
        except Exception as e:
            st.error(f"Error connecting to MMLab: {e}")