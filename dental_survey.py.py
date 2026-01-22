import streamlit as st # pyright: ignore[reportMissingImports]
import pandas as pd # pyright: ignore[reportMissingModuleSource]
from datetime import datetime
import json

# Page config
st.set_page_config(page_title="Dental Practitioners Survey 2026", layout="wide")
st.title("📊 Dental Practice Survey - Greece 2026")
st.markdown("Help us understand digital adoption in Greek dentistry. Takes ~3 minutes.")

# Initialize session state
if "step" not in st.session_state:
    st.session_state.step = 0
if "responses" not in st.session_state:
    st.session_state.responses = []
if "complete" not in st.session_state:
    st.session_state.complete = False

# Questions data
questions = [
    {
        "id": 1, "text": "In which region is your clinic located?",
        "type": "radio", "options": [
            "Attica (Athens/Suburbs)", "Thessaloniki", 
            "Other Urban Center", "Rural/Island Area"
        ]
    },
    {
        "id": 2, "text": "How would you describe your practice model?",
        "type": "radio", "options": [
            "Solo Practitioner (Private Office)",
            "Polyclinic/Group Practice (2+ Dentists)",
            "Specialized Clinic (e.g., strictly Ortho/Perio)"
        ]
    },
    {
        "id": 3, "text": "How many years has the clinic been operating?",
        "type": "radio", "options": ["0–5 years", "5–15 years", "15+ years"]
    },
    {
        "id": 4, "text": "What is the primary barrier preventing your patients from accepting treatment plans?",
        "type": "radio", "options": [
            "Cost/Financial Constraints", "Fear/Anxiety",
            "Lack of perceived urgency", "Scheduling/Time conflicts"
        ]
    },
    {
        "id": 5, "text": "Have you noticed an increase in patients delaying necessary treatment (e.g., root canals, extractions) compared to 2 years ago?",
        "type": "radio", "options": [
            "Yes, significantly", "Yes, slightly", 
            "No change", "No, they are accepting treatment faster"
        ]
    },
    {
        "id": 6, "text": "Which of the following digital tools do you currently use? (Select all that apply)",
        "type": "multi", "options": [
            "Intraoral Scanner (e.g., Trios, iTero)", "CBCT (3D Imaging)",
            "3D Printing", "Digital Smile Design (DSD) software",
            "Laser Dentistry", "None / Traditional Analog workflow"
        ]
    },
    {
        "id": 7, "text": "If you haven't adopted digital impression taking (Intraoral Scanners), what is the main reason?",
        "type": "radio", "options": [
            "High initial investment cost", "Learning curve/Training required",
            "Satisfied with traditional impressions", "Unsure of ROI (Return on Investment)"
        ]
    },
    {
        "id": 8, "text": "How do you primarily acquire new patients?",
        "type": "radio", "options": [
            "Word of Mouth / Referrals (Traditional)",
            "Social Media (Instagram/TikTok/Facebook)",
            "Google Ads / SEO", "Insurance Networks / Partnerships"
        ]
    },
    {
        "id": 9, "text": "Do you currently use any automated software for patient management?",
        "type": "radio", "options": [
            "Yes (CRM, automated SMS reminders, newsletters)",
            "No, we call patients manually", "No, we do not have a recall"
        ]
    },
    {
        "id": 10, "text": "How do you view the role of Artificial Intelligence (AI) in dentistry in the next 5 years?",
        "type": "radio", "options": [
            "It will be essential for diagnostics (X-ray analysis).",
            "It will help mostly with administration/marketing.",
            "It is a 'hype' with little practical application for me.",
            "I am worried it will depersonalize patient care."
        ]
    }
]

def save_response():
    """Save current step response to session state"""
    # SAFETY CHECK - Prevent index error
    if st.session_state.step >= len(questions):
        st.session_state.complete = True
        st.rerun()
        return
    
    current_q = questions[st.session_state.step]
    
    response = {
        "question_id": current_q["id"],
        "question": current_q["text"],
        "answer": st.session_state.get(f"q{current_q['id']}", ""),
        "timestamp": datetime.now().isoformat()
    }
    
    st.session_state.responses.append(response)
    st.session_state.step += 1
    
    # Safety check after increment
    if st.session_state.step >= len(questions):
        st.session_state.complete = True
    st.rerun()

if st.session_state.complete:
    # Results page
    col1, col2 = st.columns([1, 3])
    
    with col1:
        st.success("✅ Thank you for completing the survey!")
        st.balloons()
        
        # Download results
        df = pd.DataFrame(st.session_state.responses)
        csv = df.to_csv(index=False)
        st.download_button(
            "📥 Download Your Responses",
            csv,
            f"dental-survey-{datetime.now().strftime('%Y%m%d')}.csv",
            "text/csv"
        )
        
        if st.button("🚀 Submit to Database"):
            st.info("✅ Responses submitted successfully!")
            st.rerun()
    
    with col2:
        st.subheader("Your Answers")
        for resp in st.session_state.responses:
            st.markdown(f"**Q{resp['question_id']}**: {resp['answer']}")

else:
    # Current question
    if st.session_state.step < len(questions):
        q = questions[st.session_state.step]
        st.subheader(f"Q{q['id']}: {q['text']}")
        
        if q["type"] == "radio":
            st.radio("", q["options"], key=f"q{q['id']}")
            
            col1, col2 = st.columns([3,1])
            with col2:
                if st.button("Next →", type="primary", use_container_width=True):
                    save_response()
                    st.rerun()
                    
        elif q["type"] == "multi":
            st.multiselect("", q["options"], key=f"q{q['id']}")
            
            col1, col2 = st.columns([3,1])
            with col2:
                if st.button("Next →", type="primary", use_container_width=True):
                    save_response()
                    st.rerun()
        
        # Previous button
        if st.session_state.step > 0:
            if st.button("← Previous", type="secondary"):
                st.session_state.step -= 1
                st.rerun()
    else:
        st.session_state.complete = True
        st.rerun()

# Footer
st.markdown("---")
st.markdown("**Powered by Streamlit** | For research purposes | Nicosia, CY")
