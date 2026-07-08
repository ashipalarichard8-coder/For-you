import streamlit as st

# 1. Set up the web page tab details
st.set_page_config(
    page_title="A Special Message For You", 
    page_icon="💝", 
    layout="centered"
)

# 2. Inject Premium, Professional CSS Styling
st.markdown("""
    <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;1,400&family=Poppins:wght@400;600&display=swap" rel="stylesheet">
    
    <style>
        .stApp {
            background: linear-gradient(135deg, #fff0f3 0%, #ffccd5 100%);
            font-family: 'Poppins', sans-serif;
        }
        
        .romantic-heading {
            font-family: 'Playfair Display', serif;
            color: #5c2a3a;
            font-size: 3rem;
            text-align: center;
            margin-top: 5vh;
            margin-bottom: 10px;
            font-weight: 600;
        }
        
        .romantic-subtitle {
            font-family: 'Playfair Display', serif;
            font-style: italic;
            color: #ff4d6d;
            font-size: 1.5rem;
            text-align: center;
            margin-bottom: 40px;
        }

        .button-box {
            position: relative;
            width: 100%;
            height: 300px;
            margin: 0 auto;
            display: flex;
            justify-content: center;
            align-items: center;
        }

        .btn-yes {
            background: linear-gradient(45deg, #ff4d6d, #ff758c);
            color: white !important;
            padding: 15px 45px;
            font-size: 1.2rem;
            font-weight: 600;
            border: none;
            border-radius: 50px;
            cursor: pointer;
            box-shadow: 0 4px 15px rgba(255, 77, 109, 0.4);
            transition: transform 0.2s, box-shadow 0.2s;
            text-decoration: none;
            margin-right: 150px;
        }
        
        .btn-yes:hover {
            transform: scale(1.1);
            box-shadow: 0 6px 20px rgba(255, 77, 109, 0.6);
        }

        .btn-no {
            position: absolute;
            background: white;
            color: #7f4f5e;
            padding: 12px 35px;
            font-size: 1.1rem;
            border: 2px solid #ffccd5;
            border-radius: 50px;
            cursor: pointer;
            box-shadow: 0 4px 10px rgba(0, 0, 0, 0.05);
            transition: all 0.2s ease-out;
        }
    </style>
""", unsafe_allow_html=True)

# 3. Application Flow Logic
if 'accepted' not in st.session_state:
    st.session_state.accepted = False

if not st.session_state.accepted:
    st.markdown('<h1 class="romantic-heading">Will You Be Mine? 🌸</h1>', unsafe_allow_html=True)
    st.markdown('<p class="romantic-subtitle">Every moment with you is special...</p>', unsafe_allow_html=True)
    
    # Fully closed triple-quoted string block
    interactive_buttons_html = """
    <div class="button-box">
        <a href="?choice=yes" target="_self" class="btn-yes">Yes ✨</a>
        <button id="no-btn" class="btn-no" onmouseover="evade()" onclick="evade()">No</button>
    </div>

    <script>
        function evade() {
            const btn = document.getElementById('no-btn');
            const maxX = 250; 
            const maxY = 120;
            
            const randomX = (Math.random() - 0.5) * 2 * maxX;
            const randomY = (Math.random() - 0.5) * 2 * maxY;
            
            btn.style.transform = `translate(${randomX}px, ${randomY}px)`;
        }
    </script>
    """
    st.components.v1.html(interactive_buttons_html, height=350)
    
    query_params = st.query_params
    if query_params.get("choice") == "yes":
        st.session_state.accepted = True
        st.rerun()

else:
    st.balloons()
    st.markdown('<h1 class="romantic-heading">💖 Yay! 💖</h1>', unsafe_allow_html=True)
    st.markdown('<p class="romantic-subtitle" style="font-size: 2rem;">You\'ve made me the happiest person alive!</p>', unsafe_allow_html=True)
    st.markdown("""
        <div style="text-align: center; font-size: 5rem; animation: pulse 1.5s infinite;">
            🌸🌷🌹
        </div>
        <style>
            @keyframes pulse {
                0% { transform: scale(1); }
                50% { transform: scale(1.1); }
                100% { transform: scale(1); }
            }
        </style>
    """, unsafe_allow_html=True)