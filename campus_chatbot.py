
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# states the user message can have 
user_states = {
    'greeting': ['hi', 'hello', 'hey', 'sup', "what's up", 'good morning', 'yo'],
    'goodbye': ['bye', 'goodbye', 'see you later', 'cya', 'later', 'quit', 'exit', 'stop', 'farewell', 'leave'],
    'help': ['help', 'can you help me', 'i do not understand', 'i need assistance', 'what can you do'],
    'information_request': ['what is this', 'how do i do this', 'where do i find', 'what does this mean', 'where is the', 'how can i', 'how do i submit', 'where is the library'],
    'gratitude': ['appreciate it', 'thanks', 'thank you', 'you rock', 'much appreciated', 'thanks a lot']
    } 

# responses the bot will have to each user state
responses = {
    'greeting': 'Hello, how can I help you today?',
    'goodbye': 'Goodbye!',
    'help': 'I can answer basic questions about campus resources.',
    'information_request': 'Placeholder Text',
    'gratitude': 'No Problem! Happy to Help!',
    'unknown': 'Sorry I can not assist with that.'
}

info_request_db =  {
    'library': 'The library is accessible at all times, located in the center of campus.',
    'printer': 'The printer is located on the first floor of the library.',
    'submit': 'Assignment can be submitted through Canvas.',
    'wifi': "You can connect to the campus Wi-Fi network: 'eduroam' using your student id and password.",
    'syllabus': "You can find the syllabus on Canvas or on the professor's website.",
    'professor': 'You can look up information about the professor through the university website.'
}

# TF-IDF
corpus = []
state_labels = []
# loop through all phrases in user_states and add to the corpus
for state in user_states: 
    for phrase in user_states[state]:
        corpus.append(phrase)
        state_labels.append(state)
vectorizer = TfidfVectorizer(analyzer = 'char', ngram_range=(2,4))
X = vectorizer.fit_transform(corpus)

# determines the users intent using cosine similarity
def intent_detector(user_input):
    Y = vectorizer.transform([user_input])
    cos_sim = cosine_similarity(Y, X)[0]
    max_val = np.max(cos_sim)
    max_idx = np.argmax(cos_sim)

    if max_val >= 0.3:
        curr_state = state_labels[max_idx]
    else:
        curr_state = 'unknown'

    return curr_state


if __name__ == '__main__':
    print('Bot: Hello! I am a basic campus assistant chatbot.')
    # Chat loop, breaks if the user state is goodbye, and handles specific request if it is information request
    while True:
        user_input = input('You: ').lower()
        state = intent_detector(user_input)
        message = responses[state]
        if state == 'information_request':
            message = "I'm sorry, I don't know that one."
            for key, ans in info_request_db.items():
                if key in user_input:
                    message = ans
                    break
        print(f'Bot: {message}')
        if state == 'goodbye':
            break
            