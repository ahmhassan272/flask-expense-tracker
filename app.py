import os, io, csv
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, flash, send_file
from flask_wtf import FlaskForm
from wtforms import DecimalField, StringField, DateField, SubmitField, SelectField
from wtforms.validators import DataRequired, NumberRange, Length
from sqlalchemy import create_engine, Column, Integer, String, Date, Float
from sqlalchemy.orm import sessionmaker, declarative_base
from collections import defaultdict, OrderedDict

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DB_PATH = os.path.join(BASE_DIR, 'expenses.db')

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret')

engine = create_engine(f"sqlite:///{DB_PATH}", echo=False, future=True)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

class Expense(Base):
    __tablename__ = "expenses"
    id = Column(Integer, primary_key=True)
    amount = Column(Float, nullable=False)
    category = Column(String(50), nullable=False)
    date = Column(Date, nullable=False)
    note = Column(String(255), nullable=True)

Base.metadata.create_all(engine)

class ExpenseForm(FlaskForm):
    amount = DecimalField("Amount (£)", validators=[DataRequired(), NumberRange(min=0)])
    category = SelectField("Category", choices=[("Food","Food"),("Transport","Transport"),("Rent","Rent"),("Shopping","Shopping"),("Bills","Bills"),("Other","Other")])
    date = DateField("Date", validators=[DataRequired()])
    note = StringField("Note", validators=[Length(max=255)])
    submit = SubmitField("Add expense")

def group_by_month(items):
    # Return list of [YYYY-MM, sum] ordered by month ascending
    monthly = defaultdict(float)
    for i in items:
        key = i.date.strftime("%Y-%m")
        monthly[key] += float(i.amount or 0)
    # sort by key
    return [[k, round(v,2)] for k,v in sorted(monthly.items())]

@app.route("/", methods=["GET","POST"])
def index():
    form = ExpenseForm()
    db = SessionLocal()
    if form.validate_on_submit():
        e = Expense(amount=float(form.amount.data), category=form.category.data, date=form.date.data, note=form.note.data)
        db.add(e); db.commit()
        flash("Expense added.", "success")
        return redirect(url_for('index'))
    # query last 120 entries
    items = db.query(Expense).order_by(Expense.date.desc(), Expense.id.desc()).limit(120).all()
    # KPIs and chart data
    total = round(sum([float(i.amount or 0) for i in items]),2)
    by_cat = defaultdict(float)
    for i in items: by_cat[i.category] += float(i.amount or 0)
    labels = list(by_cat.keys())
    values = [round(by_cat[k],2) for k in labels]
    trend = group_by_month(items)
    return render_template("index.html", form=form, items=items, total=total, labels=labels, values=values, trend=trend)

@app.route("/export.csv")
def export_csv():
    db = SessionLocal()
    items = db.query(Expense).order_by(Expense.date.asc()).all()
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(["date","category","amount","note"])
    for i in items:
        w.writerow([i.date.isoformat(), i.category, f"{float(i.amount or 0):.2f}", i.note or ""])
    buf.seek(0)
    return send_file(io.BytesIO(buf.getvalue().encode("utf-8")), mimetype="text/csv", as_attachment=True, download_name="expenses.csv")

@app.route("/seed")
def seed():
    db = SessionLocal()
    if not db.query(Expense).first():
        import random
        from datetime import timedelta
        cats=["Food","Transport","Rent","Shopping","Bills","Other"]
        today = datetime.today().date()
        for d in range(1,31):
            for _ in range(random.randint(0,2)):
                db.add(Expense(amount=round(random.uniform(3,60),2), category=random.choice(cats), date=today - timedelta(days=d), note=""))
        db.commit()
    return redirect(url_for('index'))

if __name__ == "__main__":
    app.run(debug=True)
