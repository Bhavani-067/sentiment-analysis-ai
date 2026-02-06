from flask import Flask, request, render_template_string
import sqlite3

app = Flask(__name__)

# ---------- DATABASE SETUP ----------
def init_db():
    conn = sqlite3.connect("sentiment.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sentiments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT,
            sentiment TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()

# ---------- RULE-BASED AI ----------
positive_words = ["good", "great", "excellent", "amazing", "happy", "love", "awesome", "nice"]
negative_words = ["bad", "worst", "poor", "sad", "hate", "terrible", "awful", "disappoint"]

# ---------- HTML ----------
html_page = """
<!DOCTYPE html>
<html>
<head>
    <title>Sentiment Analysis</title>

    <style>
        body {
            font-family: Arial, sans-serif;
            background-image: url('https://images.unsplash.com/photo-1557683316-973673baf926');




            background-size: cover;
            background-repeat: no-repeat;
            background-attachment: fixed;
        }

        .box {
            background: rgba(255, 255, 255, 0.9);
            padding: 25px;
            margin: 80px auto;
            width: 420px;
            border-radius: 15px;
            box-shadow: 0 0 15px #000;
            text-align: center;
        }

        h2 {
            color: #4a148c;
        }

        textarea {
            width: 100%;
            height: 90px;
            border-radius: 10px;
            border: 2px solid #4a148c;
            padding: 10px;
            font-size: 14px;
        }

        button {
            background: linear-gradient(to right, #ff4081, #7c4dff);
            color: white;
            padding: 10px 25px;
            border: none;
            border-radius: 25px;
            font-size: 16px;
            cursor: pointer;
        }

        button:hover {
            background: linear-gradient(to right, #7c4dff, #ff4081);
        }

        .result {
            margin-top: 20px;
            font-size: 20px;
            font-weight: bold;
        }

        .positive { color: green; }
        .negative { color: red; }
        .neutral { color: orange; }
    </style>
</head>

<body>
    <div class="box">
        <h2>💬 Sentiment Analysis using AI 🤖</h2>

        <form method="POST">
            <textarea name="text" placeholder="✍️ Type your text here..."></textarea><br><br>
            <button type="submit">🔍 Analyze</button>
        </form>

        {% if result %}
            <div class="result
                {% if result == 'Positive' %}positive{% endif %}
                {% if result == 'Negative' %}negative{% endif %}
                {% if result == 'Neutral' %}neutral{% endif %}
            ">
                {% if result == 'Positive' %}
                    😊 Positive Sentiment
                {% elif result == 'Negative' %}
                    😞 Negative Sentiment
                {% else %}
                    😐 Neutral Sentiment
                {% endif %}
            </div>
        {% endif %}
    </div>
</body>
</html>
"""

# ---------- MAIN LOGIC ----------
@app.route("/", methods=["GET", "POST"])
def home():
    result = ""

    if request.method == "POST":
        text = request.form["text"].lower()

        pos_count = sum(word in text for word in positive_words)
        neg_count = sum(word in text for word in negative_words)

        if pos_count > neg_count:
            result = "Positive"
        elif neg_count > pos_count:
            result = "Negative"
        else:
            result = "Neutral"

        # SAVE TO DATABASE
        conn = sqlite3.connect("sentiment.db")
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO sentiments (text, sentiment) VALUES (?, ?)",
            (text, result)
        )
        conn.commit()
        conn.close()

    return render_template_string(html_page, result=result)

if __name__ == "__main__":
    app.run(debug=True)
