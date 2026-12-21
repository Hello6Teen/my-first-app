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

@sx.dialog("📊 สรุปผลการเล่นเกม")
def show_result_dialog(ans1, ans2):
 sx.ballons()
 score = 0

u_ans1 = ans1.strip().lower()
u_ans2 = ans2.strip().lower()

if u_ans1 == "eggplant":
  sx.succuess = ("✅ ข้อ 1 : ถูกต้อง")
  score += 1
else:
  sx.error(f"❌ ข้อ 1 : ไม่ถูกต้อง (คุณตอบ '{u_ans1}')")
  
sx.divider()
sx.write("นาย จารุวิทย์ จีปวน ม.4/5 36")
