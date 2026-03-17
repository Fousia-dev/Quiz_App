from flask import Flask, render_template, request, session

app = Flask(__name__)
app.secret_key = "quiz123"

questions = [
{"q":"What is the capital of France?",
"options":["Paris","London","Berlin","Rome"],
"answer":"Paris"},

{"q":"Which language is used for web development?",
"options":["Python","Java","HTML","All"],
"answer":"All"},

{"q":"What does HTML stand for?",
"options":["Hyper Text Markup Language","High Text Machine Language","Hyperlinks Text Mark Language","None"],
"answer":"Hyper Text Markup Language"},

{"q":"Who developed Python?",
"options":["Guido van Rossum","Elon Musk","Bill Gates","Dennis Ritchie"],
"answer":"Guido van Rossum"},

{"q":"Flask is a ____",
"options":["Framework","Language","Database","Library"],
"answer":"Framework"},

{"q":"Which symbol is used for comments in Python?",
"options":["#","//","/*","--"],
"answer":"#"},

{"q":"Which keyword defines a function?",
"options":["function","def","fun","define"],
"answer":"def"},

{"q":"Which data type stores True/False?",
"options":["int","bool","string","list"],
"answer":"bool"},

{"q":"Which operator means power?",
"options":["^","**","%","//"],
"answer":"**"},

{"q":"Which structure repeats code?",
"options":["loop","array","class","object"],
"answer":"loop"}
]


@app.route('/')
def login():
    return render_template("login.html")


@app.route('/quiz', methods=['GET','POST'])
def quiz():

    if 'index' not in session:
        session['index'] = 0
        session['score'] = 0

    if request.method == 'POST':
        selected = request.form.get('answer')
        correct = questions[session['index']]['answer']

        if selected == correct:
            session['score'] += 1

        session['index'] += 1

    if session['index'] >= len(questions):

        score = session['score']
        total = len(questions)
        percentage = (score/total)*100

        if percentage < 50:
            level="Needs Improvement"
        elif percentage <70:
            level="Average"
        elif percentage <90:
            level="Excellent"
        elif percentage <100:
            level="Outstanding"
        else:
            level="Brilliant"

        session.clear()

        return render_template("result.html",
                               score=score,
                               total=total,
                               percentage=percentage,
                               level=level)

    q = questions[session['index']]

    return render_template("quiz.html",
                           q=q,
                           index=session['index']+1,
                           total=len(questions))


@app.route('/answers')
def answers():
    return render_template("answers.html", questions=questions)


if __name__ == "__main__":
    app.run(debug=True)
