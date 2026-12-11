import html
import streamlit as st

def render_header():
    st.markdown(
        """
        <div class="brand-eyebrow">
            FASHION INTELLIGENCE STUDIO
        </div>
        <div class="brand-title">
            Visélle AI<span class="brand-dot">.</span>
        </div>
        <div class="brand-subtitle">
            Where Vision Meets Style.
        </div>
        <div class="header-rule"></div>
        """,
        unsafe_allow_html=True
    )


def render_upload_section():
    st.markdown(
        """
        <div class="section-kicker">01 / IMAGE STUDIO</div>
        <div class="section-title">Your Image</div>
        <div class="section-subtitle">
            Upload a fashion product image to get started.
        </div>
        """,
        unsafe_allow_html=True
    )

    uploaded_file = st.file_uploader(
        "Upload your fashion image",
        type=["jpg", "jpeg", "png", "webp"],
        key=f"image_uploader_{st.session_state.upload_version}",
        label_visibility="collapsed"
    )

    if uploaded_file is not None:
        st.image(
            uploaded_file,
            use_container_width=True
        )
        st.caption("Your image is ready for analysis.")

    else:
        st.markdown(
            """
            <div class="caption-empty">
                <div style="font-size:38px; color:#927BB9;">✧</div>
                <div style="
                    font-weight:650;
                    color:#655A77;
                    margin-top:12px;
                ">
                    Your fashion image goes here
                </div>
                <div style="font-size:12px; margin-top:7px;">
                    JPG, PNG or WEBP · Maximum 200 MB
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    return uploaded_file


def render_caption_section(
        captions=None,
        caption_index=0,
        on_previous=None,
        on_next=None
):
    st.markdown(
        """
        <div class="section-kicker">02 / AI GENERATION</div>
        <div class="section-title">AI Description</div>
        <div class="section-subtitle">
            Your fashion description, intelligently generated.
        </div>
        """,
        unsafe_allow_html=True
    )

    captions = captions or []

    if captions:
        current_caption = captions[caption_index]

        # CAPTION NAVIGATION
        left, center, right = st.columns(
            [0.12, 0.76, 0.12],
            vertical_alignment="center"
        )
        with left:
            st.button(
                "←",
                key="previous_caption",
                disabled=(caption_index == 0),
                on_click=on_previous,
                use_container_width=True
            )
        with center:
            st.code(
                current_caption,
                language=None,
                wrap_lines=True
            )
        with right:
            st.button(
                "→",
                key="next_caption",
                disabled=(caption_index >= len(captions) - 1),
                on_click=on_next,
                use_container_width=True
            )

        # CAPTION COUNTER
        st.markdown(
            f"""
            <div style="
                text-align: center;
                color: #9388A5;
                font-size: 12px;
                margin-top: 8px;
                letter-spacing: 1px;
            ">
                CAPTION {caption_index + 1} OF {len(captions)}
            </div>
            """,
            unsafe_allow_html=True
        )


    else:
        st.markdown(
            """
            <div class="caption-empty">
                <div style="font-size:34px; color:#927BB9;">✧</div>
                <div style="
                    font-weight:650;
                    color:#655A77;
                    margin-top:12px;
                ">
                    Waiting for your image
                </div>
                <div style="font-size:12px; margin-top:7px;">
                    Your generated description will appear here.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )