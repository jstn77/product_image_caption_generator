import streamlit as st

def apply_custom_styles():
    st.markdown(
        """
        <style>
        /* 01. BACKGROUND*/

        .stApp {
            background:
                radial-gradient(
                    ellipse at 10% 15%,
                    rgba(169, 132, 226, 0.48),
                    transparent 38%
                ),
                radial-gradient(
                    ellipse at 90% 15%,
                    rgba(142, 174, 245, 0.42),
                    transparent 38%
                ),
                radial-gradient(
                    ellipse at 50% 95%,
                    rgba(214, 180, 241, 0.48),
                    transparent 42%
                ),
                linear-gradient(
                    135deg,
                    #EAE3F5 0%,
                    #F2EFF9 48%,
                    #E7EAF8 100%
                );

            background-attachment: fixed;
            color: #342B49;
        }

        /* Ambient light behind glass panels */
        .stApp::before {
            content: "";
            position: fixed;

            width: 520px;
            height: 520px;

            top: 15%;
            left: 35%;

            background: rgba(255, 255, 255, 0.30);

            filter: blur(110px);
            border-radius: 50%;

            pointer-events: none;
            z-index: 0;
        }

        /* Main application content */
        .stMainBlockContainer {
            position: relative;
            z-index: 1;
        }

        .block-container {
            max-width: 1240px;
            padding: 3rem 2rem 2rem;
        }

        [data-testid="stHeader"] {
            background: transparent;
        }

        #MainMenu,
        footer {
            visibility: hidden;
        }


        /*02. BRAND HEADER*/

        .brand-eyebrow {
            font-size: 0.7rem;
            letter-spacing: 2.5px;
            font-weight: 750;
            color: #907EAF;
            margin-bottom: 9px;
        }

        .brand-title {
            font-size: 3.15rem;
            line-height: 1.1;
            font-weight: 780;
            letter-spacing: -2.5px;
            color: #342B49;
            margin: 0;
        }

        .brand-dot {
            color: #9A83C8;
        }

        .brand-subtitle {
            font-size: 0.98rem;
            color: #898196;
            margin-top: 10px;
        }

        .header-rule {
            height: 1px;
            margin: 30px 0;

            background: linear-gradient(
                90deg,
                transparent,
                rgba(151, 132, 183, 0.35),
                transparent
            );
        }


        /*03. GLASSMORPHISM*/

        .st-key-image_panel,
        .st-key-caption_panel {

            position: relative !important;
            isolation: isolate !important;

            /* Translucent glass surface */
            background:
                linear-gradient(
                    135deg,
                    rgba(255, 255, 255, 0.42),
                    rgba(255, 255, 255, 0.17) 55%,
                    rgba(222, 210, 243, 0.22)
                ) !important;

            /* Frosted glass */
            backdrop-filter:
                blur(38px)
                saturate(190%)
                brightness(108%) !important;

            -webkit-backdrop-filter:
                blur(38px)
                saturate(190%)
                brightness(108%) !important;

            /* Glass border */
            border: 1px solid rgba(255, 255, 255, 0.82) !important;
            border-radius: 28px !important;
            padding: 28px !important;

            /* Floating glass shadow */
            box-shadow:
                0 24px 60px rgba(71, 53, 111, 0.12),
                0 8px 20px rgba(71, 53, 111, 0.06),
                inset 0 1.5px 1px rgba(255, 255, 255, 0.95),
                inset 0 -1px 1px rgba(255, 255, 255, 0.30)
                !important;

            overflow: hidden !important;
        }

        /* Glass reflection */
        .st-key-image_panel::before,
        .st-key-caption_panel::before {

            content: "";

            position: absolute;
            inset: 0;

            background:
                linear-gradient(
                    125deg,
                    rgba(255, 255, 255, 0.48) 0%,
                    rgba(255, 255, 255, 0.12) 32%,
                    transparent 60%,
                    rgba(255, 255, 255, 0.18) 100%
                );

            border-radius: inherit;

            pointer-events: none;
            z-index: 0;
        }

        /* Inner luminous glass edge */
        .st-key-image_panel::after,
        .st-key-caption_panel::after {

            content: "";

            position: absolute;
            inset: 0;

            border-radius: inherit;

            box-shadow:
                inset 0 0 0 1px rgba(255, 255, 255, 0.22),
                inset 0 0 35px rgba(255, 255, 255, 0.10);

            pointer-events: none;
            z-index: 0;
        }

        /* Keep actual Streamlit content above reflections */
        .st-key-image_panel > div,
        .st-key-caption_panel > div {

            position: relative;
            z-index: 1;
        }


        /*04. SECTION TITLES*/

        .section-kicker {
            color: #9A86BB;
            font-size: 0.68rem;
            font-weight: 750;
            letter-spacing: 1.8px;
            margin-bottom: 8px;
        }

        .section-title {
            color: #393149;
            font-size: 1.4rem;
            font-weight: 700;
            letter-spacing: -0.7px;
            margin-bottom: 5px;
        }

        .section-subtitle {
            color: #928B9E;
            font-size: 0.88rem;
            margin-bottom: 22px;
            line-height: 1.5;
        }


        /*05. IMAGE PREVIEW*/

        [data-testid="stImage"] {
            background: rgba(255, 255, 255, 0.36);
            border: 1px solid rgba(255, 255, 255, 0.72);
            border-radius: 18px;
            padding: 8px;
            overflow: hidden;
            box-shadow:
                0 8px 24px rgba(70, 53, 104, 0.05),
                inset 0 1px 1px rgba(255, 255, 255, 0.8);
        }

        [data-testid="stImage"] img {
            max-height: 350px;
            object-fit: contain;
            border-radius: 12px;
        }

        /* File uploader */
        [data-testid="stFileUploader"] {
            background: rgba(255, 255, 255, 0.30);
            border: 1px dashed rgba(178, 157, 211, 0.65);
            border-radius: 17px;
            padding: 12px;
            transition: all 0.2s ease;
        }

        [data-testid="stFileUploader"]:hover {
            background: rgba(255, 255, 255, 0.48);
            border-color: #A58BCB;
        }

        [data-testid="stFileUploader"] section {
            border: none;
        }

        [data-testid="stFileUploader"] small {
            color: #958BA4;
        }


        /*06. CAPTION DISPLAY*/

        .caption-result {
            background: rgba(255, 255, 255, 0.34);
            border: 1px solid rgba(255, 255, 255, 0.72);
            border-radius: 18px;
            padding: 23px;
            min-height: 170px;
            color: #51465F;
            font-size: 1.05rem;
            line-height: 1.85;
            box-shadow:
                inset 0 1px 3px rgba(80, 60, 110, 0.025);
        }

        .caption-empty {
            min-height: 170px;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            text-align: center;
            border: 1px dashed rgba(217, 208, 232, 0.9);
            border-radius: 18px;
            background: rgba(255, 255, 255, 0.22);
            color: #968DA5;
            padding: 22px;
        }

        /* Streamlit caption code block */
        [data-testid="stCode"] {
            border-radius: 15px;
            border: 1px solid rgba(255, 255, 255, 0.85);
            background: rgba(255, 255, 255, 0.40);
            box-shadow:
                0 5px 18px rgba(70, 53, 104, 0.04);
        }


        /*07. BUTTONS*/

        .stButton > button,
        .stDownloadButton > button {
            min-height: 45px;
            border-radius: 14px;
            font-size: 0.9rem;
            font-weight: 650;
            transition: all 0.2s ease;
        }

        /* Primary button */
        .stButton > button[kind="primary"] {
            background: linear-gradient(
                135deg,
                #8872B5,
                #6E5A9B
            );
            color: #FFFFFF;
            border: 1px solid transparent;
            box-shadow:
                0 5px 15px rgba(113, 91, 155, 0.20);
        }

        .stButton > button[kind="primary"]:hover {
            background: linear-gradient(
                135deg,
                #7862A6,
                #5F4D8C
            );
            box-shadow:
                0 7px 19px rgba(113, 91, 155, 0.26);
            transform: translateY(-1px);
        }

        /* Secondary button */
        .stButton > button[kind="secondary"] {
            background: rgba(255, 255, 255, 0.48);
            color: #68577F;
            border: 1px solid rgba(255, 255, 255, 0.85);
        }

        .stButton > button[kind="secondary"]:hover {
            border-color: #B7A5D4;
            color: #554371;
            background: rgba(255, 255, 255, 0.80);
        }


        /*08. FOOTER*/

        .app-footer {
            text-align: center;
            color: #A29AAC;
            font-size: 0.78rem;
            line-height: 1.8;
            margin-top: 42px;
        }


        /*09. RESPONSIVE DESIGN*/

        @media (max-width: 760px) {
            .block-container {
                padding: 1.5rem 1rem 2rem;
            }
            .brand-title {
                font-size: 2.5rem;
            }
            .st-key-image_panel,
            .st-key-caption_panel {
                padding: 18px !important;
                border-radius: 22px !important;
            }
        }

        </style>
        """,
        unsafe_allow_html=True
    )
