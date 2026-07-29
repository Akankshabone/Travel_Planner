from flask import Flask, render_template, request
from openai import OpenAI
import re

client = OpenAI(
    api_key="",
    base_url="https://api.groq.com/openai/v1"
)

flask_app = Flask(__name__)

@flask_app.route('/')
def index():
    return render_template("index.html")

@flask_app.route('/travel', methods=['POST'])
def generate_itinerary():
    destination = request.form['destination']
    days = request.form['days']
    interests = request.form['interests']

    prompt = f"""
    Create a detailed travel roadmap for a trip to {destination} for {days} days.
    The user is interested in: {interests}.

    Present the itinerary in a day-by-day HTML table.
    Use Bootstrap classes like table and table-striped.
    """

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        resp = response.choices[0].message.content

    except Exception as e:
        return f"Groq Error: {e}"

    resp = re.sub(r"^```html", "", resp, flags=re.IGNORECASE)
    resp = re.sub(r"```$", "", resp).strip()

    return render_template("result.html", roadmap=resp)

if __name__ == "__main__":
    flask_app.run(debug=True)
