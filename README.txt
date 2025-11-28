ScienceBot: Offline AI Chatbot 🪐

ScienceBot is a lightweight, offline-capable chatbot designed to answer domain-specific questions (focused on Astronomy and the Solar System) without relying on external APIs like OpenAI or Gemini.

It utilizes TF-IDF (Term Frequency-Inverse Document Frequency) and Cosine Similarity to match user queries with a local knowledge base, making it ideal for low-resource or air-gapped environments.

🚀 Features

Zero Internet Required: Runs entirely on the local CPU.

Fast Retrieval: Instant answers using Scikit-learn's vectorization.

Portable: Can be packaged into a single .exe file.

Domain Specific: optimized for scientific Q&A.

🛠️ Tech Stack

Language: Python 3.11+

NLP Engine: Scikit-learn (TF-IDF, Cosine Similarity)

Data Handling: NumPy

Packaging: PyInstaller

📦 How to Run

Clone the repository

git clone [https://github.com/jayalshah/science-bot.git](https://github.com/jayalshah/science-bot.git)
cd science-bot


Install Dependencies

pip install -r requirements.txt


Run the Script

python main.py


🏗️ Building the Executable

To convert this script into a standalone .exe file:

pyinstaller --onefile --clean --name="ScienceBot" main.py


👤 Author

Jayal Shah

Created as an AIML Assessment Project.
