import streamlit as st
import json
import os
import time

LOCAL_FEEDBACK_DIR = "feedbacks"
os.makedirs(LOCAL_FEEDBACK_DIR, exist_ok=True)


def show_feedback_modal():
    modal_html = """
    <style>
    .modal-bg {
        position: fixed;
        top:0; left:0; width:100%; height:100%;
        background: rgba(0,0,0,0.56);
        display:flex; justify-content:center; align-items:center;
        z-index: 9999;
    }
    .modal-box {
        width: 420px;
        background:#ffffff;
        border-radius:16px;
        padding:22px;
        box-shadow:0 0 25px rgba(0,0,0,0.25);
        animation: popIn 0.28s ease;
        font-family: sans-serif;
        position: relative;
    }
    @keyframes popIn {
        from { transform: scale(0.8); opacity:0; }
        to   { transform: scale(1); opacity:1; }
    }
    .modal-close {
        position:absolute; top:8px; right:12px;
        font-size:26px; font-weight:bold; cursor:pointer;
    }
    .stars {
        display:flex; gap:10px; font-size:32px;
        margin-top:10px; cursor:pointer;
        justify-content:center;
    }
    .star { color:#ccc; transition:0.22s; }
    .star.selected { color:#ffcc00; }
    #feedback-submit {
        width:100%; margin-top:16px; padding:12px;
        border:none; border-radius:8px;
        background:#4CAF50; color:white;
        font-size:16px; cursor:pointer;
        transition:0.22s;
    }
    #feedback-submit:hover { background:#3e8e41; }
    </style>

    <div class="modal-bg" id="modal-bg">
      <div class="modal-box">
        <span class="modal-close" id="modal-close">&times;</span>

        <h3>⭐ Califica la experiencia</h3>
        <p>Selecciona de 1–5 estrellas y deja un comentario opcional.</p>

        <div class="stars" id="stars">
          <span class="star" data-val="1">&#9733;</span>
          <span class="star" data-val="2">&#9733;</span>
          <span class="star" data-val="3">&#9733;</span>
          <span class="star" data-val="4">&#9733;</span>
          <span class="star" data-val="5">&#9733;</span>
        </div>

        <textarea id="feedback-text" placeholder="Comentario opcional..."
            style="width:100%; height:90px; margin-top:14px; border-radius:8px; border:1px solid #ccc; padding:8px;"></textarea>

        <button id="feedback-submit">Enviar</button>
      </div>
    </div>

    <script>
    let selectedStars = 0;

    function updateStars(n){
        document.querySelectorAll(".star").forEach(st=>{
            const v = parseInt(st.getAttribute("data-val"));
            if(v <= n) st.classList.add("selected");
            else st.classList.remove("selected");
        });
    }

    document.querySelectorAll(".star").forEach(st=>{
        st.onclick = ()=>{
            selectedStars = parseInt(st.getAttribute("data-val"));
            updateStars(selectedStars);
        };
    });

    document.getElementById("modal-close").onclick = ()=>{
        document.getElementById("modal-bg").style.display="none";
    };

    document.getElementById("modal-bg").onclick = (e)=>{
        if(e.target.id === "modal-bg")
            document.getElementById("modal-bg").style.display="none";
    };

    document.addEventListener("keydown", function(e){
        if(e.key === "Escape"){
            document.getElementById("modal-bg").style.display="none";
        }
    });

    document.getElementById("feedback-submit").onclick = ()=>{
        const text = document.getElementById("feedback-text").value;
        const payload = { stars: selectedStars, text: text };
        window.parent.postMessage({type:"FEEDBACK_MODAL", payload: payload}, "*");
        document.getElementById("modal-bg").style.display="none";
    };
    </script>
    """

    st.markdown(modal_html, unsafe_allow_html=True)


def feedback_listener():
    js = """
    <script>
    window.addEventListener("message", event => {
        if(event.data.type === "FEEDBACK_MODAL"){
            const pyData = event.data.payload;
            window.parent.streamlitRPC.callPython("save_feedback_py", pyData);
        }
    });
    </script>
    """
    st.markdown(js, unsafe_allow_html=True)


def save_feedback_py(data: dict):

    # Enviar a backend FastAPI ---
    # try:
    #     import requests
    #     url = "http://localhost:8000/feedback"
    #     requests.post(url, json=entry, timeout=5)
    # except Exception:
    #     pass

    stars = data.get("stars", 0)
    text = data.get("text", "")

    entry = {
        "timestamp": int(time.time()),
        "stars": stars,
        "feedback": text
    }

    fname = f"feedback_{entry['timestamp']}.json"
    path = os.path.join(LOCAL_FEEDBACK_DIR, fname)

    with open(path, "w", encoding="utf-8") as f:
        json.dump(entry, f, indent=2, ensure_ascii=False)

    return True


# Registrar función para ser llamada desde JS
if "feedback_registered" not in st.session_state:
    st.session_state["feedback_registered"] = True
    st._main._register_widget_callback("save_feedback_py", save_feedback_py)
