import streamlit as st


def render_mosaic_container():
    return st.container()


def add_to_mosaic(api_base: str, img_path: str, container):
    with container:
        html = f"""
        <div class="mosaic-item">
            <img src="{api_base}/predictimage/{img_path}" 
                 style="width:100%; border-radius:6px;">
        </div>
        """
        st.markdown(html, unsafe_allow_html=True)


def mosaic_css():
    st.markdown(
        """
        <style>
        #mosaic {
            display:grid;
            grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
            gap:15px;
            margin-top:30px;
        }
        .mosaic-item img {
            transition: transform .25s ease;
        }
        .mosaic-item img:hover {
            transform: scale(1.05);
        }
        </style>
        """,
        unsafe_allow_html=True
    )
