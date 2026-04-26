from flask import Flask, render_template, request, session, redirect, url_for

app = Flask(__name__)
app.secret_key = 'justice_league_secret_key'

# Professional Question Bank
QUESTIONS = [
    {"id": 1, "q": "What is the name of the cosmic entity that powers the Green Lantern rings?", "options": ["The Spectrum", "Ion", "Parallax", "The Source"], "a": "Ion"},
    {"id": 2, "q": "Which metal is the primary weakness of Daxamites (Mon-El)?", "options": ["Lead", "Kryptonite", "Promethium", "Silver"], "a": "Lead"},
    {"id": 3, "q": "Who was the first human to ever lead the Suicide Squad?", "options": ["Rick Flag", "Amanda Waller", "Deadshot", "Peacemaker"], "a": "Rick Flag"},
    {"id": 4, "q": "What is the name of Wonder Woman's invisible jet's sentient AI?", "options": ["Lasso", "Lansinar", "Diana-One", "The Glider"], "a": "Lansinar"},
    {"id": 5, "q": "In which city does Nightwing primarily operate?", "options": ["Gotham", "Metropolis", "Blüdhaven", "Central City"], "a": "Blüdhaven"},
    {"id": 6, "q": "Who killed Superman in the 'Death of Superman' arc?", "options": ["Darkseid", "Lex Luthor", "Doomsday", "Brainiac"], "a": "Doomsday"},
    {"id": 7, "q": "What is the true name of the Joker in the 'White Knight' universe?", "options": ["Arthur Fleck", "Jack Napier", "Joe Chill", "Red Hood"], "a": "Jack Napier"},
    {"id": 8, "q": "Which Flash discovered the existence of the Multiverse?", "options": ["Wally West", "Barry Allen", "Jay Garrick", "Bart Allen"], "a": "Barry Allen"},
    {"id": 9, "q": "What is the slogan of the Sinestro Corps?", "options": ["Fear is Power", "Beware My Power", "In Blackest Night", "Might Makes Right"], "a": "Beware My Power"},
    {"id": 10, "q": "Who was the first member of the Justice League to turn traitor in 'Tower of Babel'?", "options": ["Batman", "Superman", "Flash", "Aquaman"], "a": "Batman"}
]

@app.route('/')
def index():
    session.clear()
    return render_template('index.html')

@app.route('/quiz', methods=['GET', 'POST'])
def quiz():
    if 'current_index' not in session:
        session['current_index'] = 0
        session['score'] = 0

    idx = session['current_index']

    if request.method == 'POST':
        user_answer = request.form.get('answer')
        if user_answer == QUESTIONS[idx]['a']:
            session['score'] += 1
        
        session['current_index'] += 1
        if session['current_index'] >= len(QUESTIONS):
            return redirect(url_for('results'))
        return redirect(url_for('quiz'))

    return render_template('quiz.html', 
                           question=QUESTIONS[idx], 
                           total=len(QUESTIONS), 
                           progress=(idx / len(QUESTIONS)) * 100)

@app.route('/results')
def results():
    score = session.get('score', 0)
    total = len(QUESTIONS)
    
    if score >= 9: rank = "Justice League Founder"
    elif score >= 7: rank = "Justice League Member"
    elif score >= 4: rank = "Teen Titan"
    else: rank = "Arkham Inmate"

    return render_template('results.html', score=score, total=total, rank=rank)

if __name__ == '__main__':
    app.run(debug=True)