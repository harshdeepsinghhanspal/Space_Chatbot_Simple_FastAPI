# 🚀 Space LLM Chatbot (LangChain + Groq)

A simple command-line chatbot built using LangChain and Groq LLM API,
specialized in answering questions about space and astronomy.

This project uses the `llama-3.3-70b-versatile` model via Groq to
generate intelligent responses with a space-focused system prompt.

------------------------------------------------------------------------

## 📌 Features

-   🌌 Space-specialized AI assistant
-   ⚡ Powered by Groq LLM API
-   🔗 Built with LangChain
-   🖥️ Interactive CLI chat interface
-   🎛️ Adjustable temperature & token limits

------------------------------------------------------------------------

## 🛠️ Tech Stack

-   Python 3.9+
-   LangChain
-   Groq
-   llama-3.3-70b-versatile model

------------------------------------------------------------------------

## 📂 Project Structure

. ├── chat_llm_context.py └── README.md

------------------------------------------------------------------------

## ⚙️ Installation

### 1️⃣ Clone the Repository

git clone https://github.com/your-username/space-llm-chatbot.git\
cd space-llm-chatbot

### 2️⃣ Create Virtual Environment (Recommended)

python -m venv venv\
source venv/bin/activate (On Windows:
venv`\Scripts`{=tex}`\activate`{=tex})

### 3️⃣ Install Dependencies

pip install langchain langchain-groq

------------------------------------------------------------------------

## 🔑 Setup API Key

Replace this line inside `chat_llm_context.py`:

os.environ\["GROQ_API_KEY"\] = "YOUR API KEY"

With your actual Groq API key:

os.environ\["GROQ_API_KEY"\] = "your_actual_api_key_here"

⚠️ For production, use environment variables instead of hardcoding:

Mac/Linux: export GROQ_API_KEY="your_actual_api_key_here"

Windows: setx GROQ_API_KEY "your_actual_api_key_here"

------------------------------------------------------------------------

## ▶️ Running the Application

python chat_llm_context.py

You'll see:

You:

Start asking space-related questions!

To exit:

exit\
quit\
bye

------------------------------------------------------------------------

## 🧠 How It Works

1.  A system prompt defines the assistant as a space expert.
2.  User input is injected into a prompt template.
3.  The prompt is passed to the Groq LLM.
4.  The model generates a response.
5.  The response is printed in the terminal.

Pipeline flow:

User Input → Prompt Template → Groq LLM → Response

------------------------------------------------------------------------

## 🔧 Configuration

You can modify:

temperature -- Controls creativity\
model_name -- Groq model variant\
max_tokens -- Maximum response length

------------------------------------------------------------------------

## 📈 Future Improvements

-   Add conversation memory
-   Convert to FastAPI backend
-   Add web frontend
-   Add streaming responses
-   Deploy on cloud

------------------------------------------------------------------------

## 🛡️ Security Note

Never commit your API keys to GitHub.\
Use environment variables or `.env` files.

------------------------------------------------------------------------

## 📜 License

MIT License
