from flask import Flask, render_template, request
from transformers import pipeline
app = Flask(__name__)
sentiment_analyzer = pipeline(
     "sentiment-analysis",
     model="blanchefort/ rubert-cased-sentiment")






@app.route('/', methods=["GET","POST"])
def index():
    recommendation = ""
    user_text=""
    result = ""
    result1 = ""

    if request.method == "POST":
        user_text=request.form["message"]

    result = sentiment_analyzer(user_text)[0]
    result1 = sentiment_analyzer(user_text)
    label = result["label"]

    if label == "POSITIVE":recommendation= "У тебя хорошое настроение!"
    elif label == "NEGATIVE": recommendation = "ты немного грустишь"
    else : recommendation= "нейтральное настроение"

    return render_template("index.html", recommendation=recommendation,
                           user_text=user_text, result1=result1, result2=result)

@app.route('/submit', methods=['POST'])
def submit():
    user_message = request.form['message', ""]

    if not user_message.strip():
        reply ="ты ничего не ввел - напиши что-нибудь!"
    else:
        reply = f"я получил твой текст:({user_message}). отлично! скоро дбавим AI!!!"

    return render_template("result.html",user_message=user_message,reply=reply)
if __name__ == '__main__':
    app.run(debug=True)