import time
import streamlit as sx

sx.title("⌛ เกมเติมศัพท์จับเวลา")

if "ans1_val" not in sx.session_state:
  sx.session_state.ans1_val = ""
if "ans2_val" not in sx.session_state:
  sx.session_state.ans2_val = ""
  
sx.divider()
sx.write("นาย จารุวิทย์ จีปวน ม.4/5 36")
