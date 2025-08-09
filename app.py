from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session
from models import Base, Entry

app = Flask(__name__)
app.config["SECRET_KEY"] = "dev" #terrible security practice in a production app, but this is just a demonstration

#create SQLite database
engine = create_engine("sqlite:///app.db", echo = False, future = True)
Base.metadata.create_all(engine)

@app.get("/")
def index():
	return render_template("form.html", errors={}, values={})

@app.post("/submit")
def submit():
	#copy values entered in fields
	name = (request.form.get("name") or "").strip()
	age_raw = (request.form.get("age") or "").strip()
	title = (request.form.get("title") or "").strip()
	hometown = (request.form.get("hometown") or "").strip()

	#error checks
	errors = {}
	if not name:
		errors["name"] = "Name is required"
	if not title:
		errors["title"] = "Title is required"

	age = None
	if age_raw:
		if age_raw.isdigit():
			age = int(age_raw)
		else:
			errors["age"] = "Age must be a whole number"

	#if there are errors, display them and refresh the page
	if errors:
		return render_template("form.html", errors = errors, values = {"name": name, "age": age_raw, "title": title, "hometown": hometown}), 400

	#save values from entry
	with Session(engine) as session:
		entry = Entry(name = name, age = age, title = title, hometown = hometown)
		session.add(entry)
		session.commit()
		session.refresh(entry)

	#redirect to confirmation page
	return redirect(url_for("confirm", name = entry.name, createdAt = entry.createdAt.isoformat()))

@app.get("/confirm")
def confirm():
	name = request.args.get("name")
	createdAt = request.args.get("createdAt")
	if not name or not createdAt:
		#redirect anyone who goes to /confirm direclty instead of through the form
		return redirect(url_for("index"))

	try:
		createdAt = datetime.fromisoformat(createdAt)
	except ValueError:
		return redirect(url_for("index"))


	with Session(engine) as session:
		current = session.get(Entry, (name, createdAt))
		if current is None:
			return redirect(url_for("index"))
		previousStatement = (select(Entry).where((Entry.name != name) & (Entry.createdAt != createdAt)).order_by(Entry.createdAt.desc()))
		previous = session.execute(previousStatement).scalars().all()
	
	return render_template("confirm.html", current = current, previous = previous)

if __name__ == "__main__":
	app.run(debug=True)