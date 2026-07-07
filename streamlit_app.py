import streamlit as st
import requests

API_URL = "http://localhost:8000/ask"

st.set_page_config(page_title="Medicine Information Assistant", page_icon=":pill:")

st.title("Medicine Information Assistant")
st.caption("Ask about uses, side effects, dosage, or precautions for a medicine.")

st.warning(
    "This tool provides general information from drug labeling documents. "
    "It is not a substitute for advice from a doctor or pharmacist."
)

st.write("Try asking about:")
cols = st.columns(5)
sample_drugs = ["Ibuprofen", "Acetaminophen", "Amoxicillin", "Metformin", "Aspirin"]
clicked_drug = None
for col, drug in zip(cols, sample_drugs):
    if col.button(drug):
        clicked_drug = drug

default_question = f"What is {clicked_drug} used for?" if clicked_drug else ""
question = st.text_input(
    "Your question",
    value=default_question,
    placeholder="e.g. What are the side effects of ibuprofen?",
)

ask_clicked = st.button("Ask", type="primary")

if (ask_clicked or clicked_drug) and question:
    with st.spinner("Checking trusted sources..."):
        try:
            resp = requests.post(API_URL, json={"question": question}, timeout=60)
            resp.raise_for_status()
            data = resp.json()

            st.markdown("### Answer")
            st.write(data["answer"])

            if data.get("sources"):
                with st.expander("Sources used for this answer"):
                    for s in data["sources"]:
                        st.write(f"- {s['drug']} - {s['section']} ({s['source']})")

        except requests.exceptions.ConnectionError:
            st.error(
                "Could not reach the backend. Make sure the FastAPI server is running: "
                "uvicorn app.main:app --reload"
            )
        except Exception as e:
            st.error(f"Something went wrong: {e}")

st.divider()
st.caption(
    "In an emergency, or if you think you may be experiencing an overdose or severe "
    "allergic reaction, contact emergency services or poison control immediately."
)
