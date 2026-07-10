# DecodeLabs AI Internship - Project 1

## 🤖 Advanced Rule-Based AI Chatbot Engine
An industrial-grade, deterministic "White Box" logic system built from scratch to simulate human interaction using continuous loops, rigid control flows, input sanitization, and state management.

---

## 🛠️ Key Architectural Features
* *Input Sanitization & Normalization:* Implements .strip() and .lower() filters to guarantee error-free user string validation (Page 10 Training Directive).
* *Deterministic Logic State Machine:* Tracks conversational contexts dynamically via memory states (ROOT, GET_NAME, SUPPORT_MENU) to manage multi-layered nested conversations.
* *Audit Trail Logger:* Automatically builds and logs chronological execution checkpoints with precise timestamps to chat_history.txt.
* *Zero Hallucination Risk:* Designed purely on strict hard-coded logic paths ensuring absolute predictability.

---

## 📦 How to Run the System Locally

### Pre-requisites
Make sure you have Python installed on your local machine.

### Execution
1. Clone this repository or download the source files.
2. Open your terminal in the project directory and run:
   ```bash
   python chatbot.py