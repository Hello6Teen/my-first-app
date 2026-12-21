import time
import streamlit as sx

sx.title("⌛ เกมเติมศัพท์จับเวลา")

if "ans1_val" not in sx.session_state:
  sx.session_state.ans1_val = ""
if "ans2_val" not in sx.session_state:
  sx.session_state.ans2_val = ""

def reset_game() :
  sx.session_state.ans1_val = ""
  sx.session_state.ans2_val = ""
  sx.session_state.start = time.time()
  sx.session_state.is_end = false
  
sx.divider()
sx.write("นาย จารุวิทย์ จีปวน ม.4/5 36")
