from flask import Flask, render_template, request, redirect
from models import db, Class
import os

app = Flask(__name__)

# ✅ WORKS BOTH LOCALLY AND ON GCP
if os.environ.get('GAE_ENV') == 'standard':
    # Cloud (App Engine)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:////tmp/gym.db'
else:
    # Local (Windows safe)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///gym.db'

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    db.create_all()

# ---------------- HOME ----------------
@app.route('/')
def index():
    classes = Class.query.all()
    return render_template('index.html', classes=classes)

# ---------------- ADD ----------------
@app.route('/add', methods=['GET', 'POST'])
def add_class():
    if request.method == 'POST':
        try:
            name = request.form['name']
            trainer = request.form['trainer']
            date = request.form['date']
            duration = int(request.form['duration'])
            capacity = int(request.form['capacity'])

            if not name or not trainer or not date:
                return "Invalid input!"

            new_class = Class(
                name=name,
                trainer=trainer,
                date=date,
                duration=duration,
                capacity=capacity
            )

            db.session.add(new_class)
            db.session.commit()

            return redirect('/')

        except:
            return "Invalid input format!"

    return render_template('add_class.html', c=None)

# ---------------- DELETE ----------------
@app.route('/delete/<int:id>')
def delete_class(id):
    c = Class.query.get_or_404(id)
    db.session.delete(c)
    db.session.commit()
    return redirect('/')

# ---------------- EDIT ----------------
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_class(id):
    c = Class.query.get_or_404(id)

    if request.method == 'POST':
        try:
            name = request.form['name']
            trainer = request.form['trainer']
            date = request.form['date']
            duration = int(request.form['duration'])
            capacity = int(request.form['capacity'])

            if not name or not trainer or not date:
                return "Invalid input!"

            c.name = name
            c.trainer = trainer
            c.date = date
            c.duration = duration
            c.capacity = capacity

            db.session.commit()
            return redirect('/')

        except:
            return "Invalid input format!"

    return render_template('add_class.html', c=c)

# ---------------- REPORT ----------------
@app.route('/report', methods=['GET', 'POST'])
def report():
    trainers = db.session.query(Class.trainer).distinct().all()

    results = []
    total_classes = 0
    avg_duration = 0

    if request.method == 'POST':
        start_date = request.form['start_date']
        end_date = request.form['end_date']
        trainer = request.form['trainer']

        query = Class.query

        if start_date and end_date:
            query = query.filter(Class.date.between(start_date, end_date))

        if trainer:
            query = query.filter(Class.trainer == trainer)

        results = query.all()

        total_classes = len(results)

        if total_classes > 0:
            avg_duration = sum(c.duration for c in results) / total_classes

    return render_template(
        'report.html',
        trainers=trainers,
        results=results,
        total_classes=total_classes,
        avg_duration=avg_duration
    )

# ---------------- RUN ----------------
if __name__ == '__main__':
    app.run(debug=True)