import streamlit as st


def inject_feedback_popup():
    st.markdown(
        """
        <style>
        #feedback_popup {
            position: fixed;
            top:0; left:0;
            width:100%; height:100%;
            background: rgba(0,0,0,0.70);
            display:none;
            align-items:center;
            justify-content:center;
            z-index:9999;
        }
        #feedback_box {
            background:#1b1b1b;
            padding:30px;
            border-radius:10px;
            width:400px;
            color:white;
            text-align:center;
            border:1px solid #333;
        }
        .star {
            font-size:32px;
            cursor:pointer;
            padding:5px;
        }
        </style>

        <div id="feedback_popup">
            <div id="feedback_box">
                <h3>Califica el resultado</h3>
                <div id="stars">
                    <span class="star" onclick="selectStar(1)">★</span>
                    <span class="star" onclick="selectStar(2)">★</span>
                    <span class="star" onclick="selectStar(3)">★</span>
                    <span class="star" onclick="selectStar(4)">★</span>
                    <span class="star" onclick="selectStar(5)">★</span>
                </div>
                <textarea id="feedback_text" rows="4"
                          style="width:100%; margin-top:15px;"></textarea>
                <br><br>
                <button onclick="submitFeedback()" style="padding:8px 25px;">Enviar</button>
                <button onclick="closePopup()" style="padding:8px 20px; margin-left:10px;">Cancelar</button>
            </div>
        </div>

        <script>
        let selectedStars = 0;

        function openFeedback() {
            document.getElementById('feedback_popup').style.display='flex';
        }
        function closePopup() {
            document.getElementById('feedback_popup').style.display='none';
        }
        function selectStar(n) {
            selectedStars = n;
            let stars = document.getElementsByClassName('star');
            for (let i=0;i<stars.length;i++){
                stars[i].style.color = (i<n) ? '#FFD700' : '#555';
            }
        }
        function submitFeedback() {
            const text = document.getElementById("feedback_text").value;
            const stars = selectedStars;
            window.parent.postMessage(
                {type:"FEEDBACK_SUBMIT", data:{text:text, stars:stars}},
                "*"
            );
            closePopup();
        }
        document.addEventListener("keydown", function(e){
            if (e.key === "Escape") closePopup();
        });
        </script>
        """,
        unsafe_allow_html=True
    )
