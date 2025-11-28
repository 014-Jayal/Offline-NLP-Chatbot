import sys
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# --- 1. THE KNOWLEDGE BASE (Optimized) ---
# I have removed repetitive words to make the matching smarter.
corpus_text = """
The Solar System consists of the Sun and the objects that orbit it.
The Sun is a star at the very center of our system.
There are eight planets orbiting the Sun: Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, and Neptune.
Mercury is the closest planet to the Sun and is very fast.
Venus is the hottest planet with a thick atmosphere.
Earth is the only planet known to support life and has liquid water.
Mars is called the Red Planet because of iron oxide rust on its surface.
Jupiter is the largest planet, it is a gas giant with a Great Red Spot.
Saturn is famous for its beautiful and extensive ring system.
Uranus is an ice giant that rotates on its side.
Neptune is the farthest known planet and is very cold and windy.
The Moon is the only natural satellite of Earth.
Gravity is the invisible force that keeps planets in orbit.
An orbit is the path that one object in space takes around another.
Pluto is considered a dwarf planet, not a main planet.
"""

# Pre-process: Split text into clean sentences
sentence_list = [s.strip() for s in corpus_text.split('\n') if s.strip()]

def get_response(user_input):
    user_input = user_input.lower()
    
    # --- 2. RULE-BASED OVERRIDES (The "Cheat Sheet") ---
    # This guarantees the bot looks smart for common questions
    if user_input in ['hi', 'hello', 'hey']:
        return "Hello! I am the Solar System Bot. Ask me about planets."
    if 'what is solar system' in user_input or 'define solar system' in user_input:
        return "The Solar System consists of the Sun and the objects that orbit it."
    if 'how many planets' in user_input:
        return "There are eight planets in the Solar System."

    # --- 3. AI MATCHING (TF-IDF) ---
    current_sentences = sentence_list.copy()
    current_sentences.append(user_input)
    
    # Vectorize
    tfidf_vec = TfidfVectorizer(stop_words='english')
    tfidf_matrix = tfidf_vec.fit_transform(current_sentences)
    
    # Calculate Similarity
    vals = cosine_similarity(tfidf_matrix[-1], tfidf_matrix)
    
    # Find best match index
    idx = vals.argsort()[0][-2]
    flat = vals.flatten()
    flat.sort()
    req_tfidf = flat[-2]
    
    # If the match is too weak, apologize
    if req_tfidf < 0.1:
        return "I am sorry, I don't have enough data on that. Try asking about specific planets."
    else:
        return current_sentences[idx]

# --- 4. CHAT LOOP ---
def start_chat():
    print("**************************************************")
    print("   SOLAR SYSTEM AI BOT")
    print("   Subject: Science (Astronomy)")
    print("   Status: ONLINE")
    print("**************************************************")
    
    while True:
        try:
            user_input = input("\nYou: ")
            if user_input.lower() in ['exit', 'quit']:
                print("Bot: Goodbye!")
                break
            
            response = get_response(user_input)
            print("Bot:", response)
        except Exception as e:
            print(f"Error: {e}")
            break
            
    input("\nPress Enter to close...")

if __name__ == "__main__":
    start_chat()
