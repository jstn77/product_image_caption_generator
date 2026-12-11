
import streamlit as st
from io import BytesIO
from PIL import Image

from load.blip_full import load_blip_model, generate_caption
from ui.styles import apply_custom_styles
from ui.components import render_header, render_upload_section, render_caption_section

# PAGE CONFIG
st.set_page_config(
    page_title="Visélle AI",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed"
)

apply_custom_styles()

# SESSION STATE
defaults = {
    "caption": None,
    "captions": [],
    "caption_index": 0,
    "image_bytes": None,
    "image_name": None,
    "upload_version": 0,
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

def clear_image():
    st.session_state.caption = None
    st.session_state.captions = []
    st.session_state.caption_index = 0

    st.session_state.image_bytes = None
    st.session_state.image_name = None

    st.session_state.upload_version += 1

def previous_caption():
    if st.session_state.caption_index > 0:
        st.session_state.caption_index -= 1

    st.session_state.caption = st.session_state.captions[
        st.session_state.caption_index
    ]

def next_caption():
    if st.session_state.caption_index < len(st.session_state.captions) - 1:
        st.session_state.caption_index += 1

    st.session_state.caption = st.session_state.captions[
        st.session_state.caption_index
    ]

def save_caption(new_caption):
    st.session_state.captions.append(new_caption)

    st.session_state.caption_index = len(
        st.session_state.captions
    ) - 1

    st.session_state.caption = new_caption

def generate_image_caption(image, sample=False):
    processor, model, device = load_blip_model()

    return generate_caption(
        image,
        processor,
        model,
        device,
        sample=sample
    )

# HEADER
render_header()

# MAIN CONTENT
left_col, right_col = st.columns([1, 1], gap="large")

# IMAGE STUDIO
with left_col:
    with st.container(key="image_panel"):
        uploaded_file = render_upload_section()
        if uploaded_file is not None:

            new_bytes = uploaded_file.getvalue()

            if new_bytes != st.session_state.image_bytes:
                st.session_state.image_bytes = new_bytes
                st.session_state.image_name = uploaded_file.name

                st.session_state.caption = None
                st.session_state.captions = []
                st.session_state.caption_index = 0

            image = Image.open(
                BytesIO(st.session_state.image_bytes)
            ).convert("RGB")

            st.markdown("<div style='height:12px'></div>",
                        unsafe_allow_html=True)

            if st.button(
                "✦  Generate Caption",
                type="primary",
                use_container_width=True,
                key="generate_button"
            ):
                try:
                    with st.spinner("Analyzing your fashion image..."):
                        new_caption = generate_image_caption(
                            image,
                            sample=False
                        )

                        save_caption(new_caption)

                except Exception as error:
                    st.error(f"Generation failed: {error}")

            st.button(
                "Clear Image",
                type="secondary",
                use_container_width=True,
                on_click=clear_image,
                key="clear_button"
            )

# AI DESCRIPTION
with right_col:
    with st.container(key="caption_panel"):
        render_caption_section(
            captions=st.session_state.captions,
            caption_index=st.session_state.caption_index,
            on_previous=previous_caption,
            on_next=next_caption
        )
        if st.session_state.caption:
            if st.button(
                "↻  Regenerate Caption",
                use_container_width=True,
                key="regenerate_button"
            ):
                try:
                    image = Image.open(
                        BytesIO(st.session_state.image_bytes)
                    ).convert("RGB")

                    with st.spinner("Creating another description..."):
                        new_caption = generate_image_caption(
                            image,
                            sample=True
                        )

                        save_caption(new_caption)

                    st.rerun()

                except Exception as error:
                    st.error(f"Regeneration failed: {error}")

# FOOTER
st.markdown(
    """
    <div class="app-footer">
        Visélle AI · Powered by BLIP Full Fine-Tuning
        <br>
        Your Fashion, Described by AI.
    </div>
    """,
    unsafe_allow_html=True
)