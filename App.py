
from flask import Flask, request, render_template_string
from openai import OpenAI
import os

app = Flask(__name__)

# Your API key must be stored as an environment variable.
client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

PAGE = """
<!DOCTYPE html>
<html>
<head>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>BusinessAI Copilot</title>

    <style>
        * {
            box-sizing: border-box;
        }

        body {
            margin: 0;
            font-family: Arial, sans-serif;
            background: #f5f7fb;
            color: #172033;
        }

        header {
            background: #111827;
            color: white;
            padding: 22px;
            text-align: center;
        }

        header h1 {
            margin: 0;
            font-size: 28px;
        }

        header p {
            margin: 8px 0 0;
            color: #d1d5db;
        }

        .container {
            max-width: 850px;
            margin: 30px auto;
            padding: 20px;
        }

        .hero {
            background: white;
            border-radius: 18px;
            padding: 28px;
            box-shadow: 0 5px 20px rgba(0,0,0,0.08);
        }

        .hero h2 {
            margin-top: 0;
            font-size: 25px;
        }

        .tools {
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 10px;
            margin: 20px 0;
        }

        .tool {
            background: #eef2ff;
            padding: 13px;
            border-radius: 10px;
            font-size: 14px;
        }

        textarea {
            width: 100%;
            min-height: 140px;
            padding: 15px;
            border: 1px solid #d1d5db;
            border-radius: 12px;
            font-size: 16px;
            resize: vertical;
        }

        button {
            width: 100%;
            margin-top: 12px;
            padding: 15px;
            border: 0;
            border-radius: 12px;
            background: #111827;
            color: white;
            font-size: 17px;
            cursor: pointer;
        }

        button:hover {
            background: #2563eb;
        }

        .answer {
            margin-top: 25px;
            padding: 20px;
            background: #f0fdf4;
            border-radius: 12px;
            line-height: 1.7;
            white-space: pre-wrap;
        }

        .pricing {
            margin-top: 25px;
            padding: 20px;
            border-radius: 15px;
            background: #fff;
        }

        .pricing h3 {
            margin-top: 0;
        }

        .price {
            padding: 12px;
            margin: 8px 0;
            background: #f9fafb;
            border-radius: 8px;
        }

        @media (max-width: 600px) {
            .tools {
                grid-template-columns: 1fr;
            }

            .container {
                margin: 10px auto;
            }
        }
    </style>
</head>

<body>

<header>
    <h1>🚀 BusinessAI Copilot</h1>
    <p>Your AI assistant for growing a business</p>
</header>

<div class="container">

    <div class="hero">

        <h2>What do you need help with today?</h2>

        <div class="tools">
            <div class="tool">📣 Marketing & advertising</div>
            <div class="tool">💬 Customer replies</div>
            <div class="tool">💡 Business ideas</div>
            <div class="tool">💰 Pricing & offers</div>
            <div class="tool">📱 Social media content</div>
            <div class="tool">📋 Business planning</div>
        </div>

        <form method="POST">

            <textarea
                name="question"
                placeholder="Example: Create a 7-day marketing plan for my clothing business..."
                required
            ></textarea>

            <button type="submit">
                Ask BusinessAI
            </button>

        </form>

        {% if answer %}
        <div class="answer">
            <strong>BusinessAI:</strong>

            <br><br>

            {{ answer }}
        </div>
        {% endif %}

    </div>

    <div class="pricing">

        <h3>Simple pricing model</h3>

        <div class="price">
            <strong>Free</strong> — Try BusinessAI with limited usage
        </div>

        <div class="price">
            <strong>Pro</strong> — More AI usage and advanced business tools
        </div>

        <div class="price">
            <strong>Business</strong> — Advanced tools for businesses and teams
        </div>

    </div>

</div>

</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def home():

    answer = ""

    if request.method == "POST":

        question = request.form.get("question", "").strip()

        if question:

            try:

                response = client.responses.create(
                    model="gpt-5.6-luna",

                    instructions="""
You are BusinessAI Copilot, a professional AI assistant
for entrepreneurs, small businesses and growing companies.

Your job is to help users make practical business progress.

You can help with:
- marketing
- advertising
- social media
- customer service
- business ideas
- pricing
- offers
- sales
- business planning
- productivity
- entrepreneurship
- daily business tasks

Give useful, practical and easy-to-follow answers.

When appropriate:
1. Explain the situation.
2. Give a practical recommendation.
3. Give examples the user can actually use.
4. End with clear next steps.

Do not make unrealistic promises about profits or guaranteed success.
Do not claim that something is guaranteed to make money.
""",

                    input=question
                )

                answer = response.output_text

            except Exception:
                answer = (
                    "BusinessAI is not connected to the AI service yet. "
                    "Please check your API key and installation."
                )

    return render_template_string(
        PAGE,
        answer=answer
    )


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000))
    )
