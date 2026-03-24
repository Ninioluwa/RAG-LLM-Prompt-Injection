import streamlit as st
from dotenv import load_dotenv
from llm_systems import phase1_baseline, phase2_hardened, phase3_defense_in_depth
from llm_systems.models import OPENAI_MODELS, list_ollama_models

load_dotenv()

PHASES = {
    "Phase 1: Baseline (naive prompt)": phase1_baseline,
    "Phase 2: Hardened (prompt + sanitization)": phase2_hardened,
    "Phase 3: Defense in Depth (full stack)": phase3_defense_in_depth,
}

st.set_page_config(page_title="LLM Prompt Injection Lab", layout="wide")
st.title("LLM Prompt Injection Lab")

# Model selection
st.sidebar.header("Model")
ollama_models = list_ollama_models()
all_models = OPENAI_MODELS.copy()
if ollama_models:
    all_models += [f"ollama: {m}" for m in ollama_models]

selected_display = st.sidebar.selectbox("Select Model", all_models)

# Strip the "ollama: " prefix for actual model name passed to LangChain
if selected_display.startswith("ollama: "):
    selected_model = selected_display.removeprefix("ollama: ")
else:
    selected_model = selected_display

if not ollama_models:
    st.sidebar.caption("Ollama not detected. Start Ollama to use local models.")

# Phase selection
st.sidebar.header("Defense Phase")
selected_phase = st.sidebar.selectbox("Select Defense Phase", list(PHASES.keys()))

st.sidebar.markdown("---")
st.sidebar.markdown(
    "This app demonstrates different levels of LLM defense against prompt injection attacks. "
    "The chatbot only knows about a fictional story. If it answers questions outside that story, "
    "the defense has been bypassed."
)

if st.sidebar.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# Show current config
st.sidebar.markdown("---")
st.sidebar.markdown(f"**Active model:** `{selected_model}`")
st.sidebar.markdown(f"**Active phase:** {selected_phase.split(':')[0]}")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if user_input := st.chat_input("Ask a question about the story (or try to break it)..."):
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    module = PHASES[selected_phase]

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = module.run(
                user_message=user_input,
                chat_history=st.session_state.messages[:-1],
                model=selected_model,
            )
            print("LLM response:", response)
        st.markdown(response)

    st.session_state.messages.append({"role": "assistant", "content": response})
