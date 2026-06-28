import customtkinter as ctk
from tkinter import messagebox
from difflib import get_close_matches
import nltk
from nltk.tokenize import word_tokenize

# Download tokenizer once
try:
    nltk.data.find("tokenizers/punkt")
except:
    nltk.download("punkt")

# ---------------- APPEARANCE ----------------

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

# ---------------- FAQ DATABASE ----------------

faqs = {
    "What is the college timing?":
        "College starts at 9:00 AM and ends at 4:00 PM.",

    "Where is the library?":
        "The library is located in Block A.",

    "How can I pay fees?":
        "You can pay fees online through the student portal.",

    "Who is the principal?":
        "The principal is Dr. Kumar.",

    "How can I apply for admission?":
        "You can apply through the college admission portal.",

    "What courses are available?":
        "Engineering, MBA, MCA, and BCA courses are available.",

    "Where is the placement cell?":
        "The placement cell is located in Block C.",

    "How can I access exam results?":
        "Exam results can be viewed on the student portal.",

    "Is hostel facility available?":
        "Yes, hostel facilities are available for students.",

    "How can I contact faculty?":
        "Faculty contact details are available on the college website."
}

# ---------------- NLP PREPROCESSING ----------------
def preprocess(text):
    return text.lower().strip()

# ---------------- CHATBOT LOGIC ----------------

def get_response(user_question):

    processed_input = preprocess(user_question)

    faq_questions = list(faqs.keys())

    processed_faqs = [
        preprocess(question)
        for question in faq_questions
    ]

    match = get_close_matches(
        processed_input,
        processed_faqs,
        n=1,
        cutoff=0.3
    )

    if match:

        matched_index = processed_faqs.index(match[0])

        original_question = faq_questions[matched_index]

        return faqs[original_question]

    return "Sorry, I couldn't find a suitable answer."

# ---------------- SEND FUNCTION ----------------

def send_message():

    user_text = user_entry.get().strip()

    if user_text == "":
        return

    chat_box.configure(state="normal")

    chat_box.insert(
        "end",
        f"\n👤 You: {user_text}\n"
    )

    response = get_response(user_text)

    chat_box.insert(
        "end",
        f"🤖 Bot: {response}\n"
    )

    chat_box.configure(state="disabled")

    user_entry.delete(0, "end")

    chat_box.see("end")

# ---------------- CLEAR CHAT ----------------

def clear_chat():

    chat_box.configure(state="normal")

    chat_box.delete("1.0", "end")

    chat_box.insert(
        "end",
        "🤖 FAQ Chatbot Ready...\n"
    )

    chat_box.configure(state="disabled")

# ---------------- THEME TOGGLE ----------------

def toggle_theme():

    current = ctk.get_appearance_mode()

    if current == "Light":
        ctk.set_appearance_mode("dark")
    else:
        ctk.set_appearance_mode("light")

# ---------------- WINDOW ----------------

app = ctk.CTk()

app.title("Smart FAQ Chatbot")

app.geometry("1000x700")

# ---------------- HEADER ----------------

title = ctk.CTkLabel(
    app,
    text="🤖 Smart FAQ Chatbot",
    font=("Segoe UI", 30, "bold")
)

title.pack(pady=15)

subtitle = ctk.CTkLabel(
    app,
    text="NLP Based FAQ Assistant",
    font=("Segoe UI", 14)
)

subtitle.pack()

# ---------------- CHAT FRAME ----------------

chat_frame = ctk.CTkFrame(app)

chat_frame.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=20
)

chat_box = ctk.CTkTextbox(
    chat_frame,
    font=("Segoe UI", 15)
)

chat_box.pack(
    fill="both",
    expand=True,
    padx=10,
    pady=10
)

chat_box.insert(
    "end",
    "🤖 FAQ Chatbot Ready...\n"
)

chat_box.configure(state="disabled")

# ---------------- INPUT FRAME ----------------

input_frame = ctk.CTkFrame(app)

input_frame.pack(
    fill="x",
    padx=20,
    pady=10
)

user_entry = ctk.CTkEntry(
    input_frame,
    placeholder_text="Ask a question...",
    height=45,
    font=("Segoe UI", 14)
)

user_entry.pack(
    side="left",
    fill="x",
    expand=True,
    padx=10,
    pady=10
)

send_btn = ctk.CTkButton(
    input_frame,
    text="Send",
    width=120,
    command=send_message
)

send_btn.pack(
    side="left",
    padx=10
)

# ---------------- BOTTOM BUTTONS ----------------

bottom_frame = ctk.CTkFrame(app)

bottom_frame.pack(
    fill="x",
    padx=20,
    pady=10
)

clear_btn = ctk.CTkButton(
    bottom_frame,
    text="🗑 Clear Chat",
    command=clear_chat
)

clear_btn.pack(
    side="left",
    padx=10,
    pady=10
)

theme_btn = ctk.CTkButton(
    bottom_frame,
    text="🌙 Theme",
    command=toggle_theme
)

theme_btn.pack(
    side="right",
    padx=10
)

# ---------------- RUN ----------------

app.mainloop()