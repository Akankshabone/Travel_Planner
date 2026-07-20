from flask import Flask, render_template, request
from openai import OpenAI
import os
import re

# Initialize Flask app
flask_app = Flask(__name__)

# Configure Grok (xAI)
client = OpenAI(
    api_key="",
    base_url="https://api.groq.com/openai/v1"
)

@flask_app.route('/', methods=['GET'])
def index():
    return render_template("index.html")

@flask_app.route('/travel', methods=['POST'])
def generate_itinerary():
    destination = request.form['destination']
    days = int(request.form['days'])
    interests = request.form['interests']

    prompt = f"""
    Create a detailed travel roadmap for a trip to {destination} for {days} days.

    User interests:
    {interests}

    Requirements:
    - Create a day-by-day itinerary.
    - Return the result as an HTML table.
    - Use Bootstrap classes such as:
      table table-striped table-hover table-bordered
    - Include Morning, Afternoon, and Evening activities.
    - Make the itinerary modern, practical, and visually appealing.
    - Return ONLY HTML code.
    """

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "system",
                    "content": "You are a professional travel planner."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.7
        )

        resp = response.choices[0].message.content.strip()

        # Remove markdown code blocks if present
        resp = re.sub(r"^```html\s*", "", resp, flags=re.IGNORECASE)
        resp = re.sub(r"^```\s*", "", resp)
        resp = re.sub(r"\s*```$", "", resp)

        return render_template("result.html", roadmap=resp)

    except Exception as e:
        return f"Error generating itinerary: {str(e)}", 500


if __name__ == '__main__':
    flask_app.run(debug=True)
