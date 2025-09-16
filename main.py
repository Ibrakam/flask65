from flask import Flask, render_template

app = Flask(__name__)

questions = [
    {'id': 1, 'title': "Как создать ендпоинт во Flask", 'text': "Я новичок и хочу изучить Flask"},
    {'id': 2, 'title': "Что такое Джанго", 'text': 'Я новичок и хочу изучить Django'}
]
answers = [

]


# print(questions)
# for i in questions:
#     print(f"{i['id']}")
# 1 question id-1 title-dskjdfs
# 2 question id-2


@app.route('/')
def home():
    return render_template('index.html', questions=questions)


@app.route("/question/<int:pk>")
def exact_question(pk: int):
    question = next((q for q in questions if q["id"] == pk))
    if question:
        return render_template('exact-question.html', question=question)
    return "Такого вопроса нету"


# @app.route("/user/<int:pk>")
# def get_user(pk: int):
#     return f"User id is {pk}"


# @app.route("/render/<string:name>")
# def render_html(name: str):
#     return render_template("index.html", name=name)


app.run(debug=True)
