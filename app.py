from http.client import responses


import google.generativeai as genai
from flask import Flask, render_template, request

# Configure Gemini API
genai.configure(api_key="AIzaSyAcMHwX3J0dh86xNGajLrmNwMpv7x636Aw")  # Replace with your real API key
model = genai.GenerativeModel("gemini-1.5-flash")

# Initialize Flask app
flask_app = Flask(__name__)

@flask_app.route('/', methods=['GET'])
def index():
    return render_template("index.html")

@flask_app.route('/travel', methods=['POST'])
def generate_itinerary():
    destination = request.form['destination']
    days = int(request.form['days'])
    interests = request.form['interests']

    # Prompt for Gemini model
    prompt = f"""
    Create a detailed travel roadmap for a trip to {destination} for {days} days.
    The user is interested in: {interests}.
    Present the itinerary in a day-by-day table using HTML <table> tags.
    Style it with Bootstrap classes (e.g., table, table-striped).
    make it in modern way.
    """

    # Get response from Gemini
    response = model.generate_content(prompt)
    resp = response.text.strip()
    import re
    # This removes anything like ```html or '''html at the beginning and ``` or ''' at the end
    resp = re.sub(r"^(```|''')\s*html\s*", "", resp, flags=re.IGNORECASE)
    resp = re.sub(r"(```|''')$", "", resp, flags=re.IGNORECASE).strip()

    return render_template("result.html", roadmap=resp)

    return response

if __name__ == '__main__':
    flask_app.run(debug=True)
#from multiprocessing.spawn import old_main_modules