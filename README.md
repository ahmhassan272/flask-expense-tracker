# Flask Expense Tracker

A personal finance dashboard built with **Flask** where users can log expenses, view charts, and export CSV reports.

![Dashboard](docs/screenshot-dashboard.png)
![Add Expense](docs/screenshot-add.png)
![Export CSV](docs/screenshot-export.png)

## 🚀 Features
- Add expenses with category, amount, date, and note
- Dashboard with:
  - Category breakdown (doughnut chart)
  - Monthly spending trend (line chart)
  - KPIs (total over last entries)
- Export all data to CSV
- Demo **/seed** route generates sample data
- Responsive UI with **Bootstrap 5**

## 🛠 Tech Stack
- **Backend:** Flask, SQLAlchemy, WTForms
- **Frontend:** Bootstrap 5, Chart.js
- **Database:** SQLite (dev)
- **Data:** Pandas for aggregation & CSV export

## ⚡ Setup (Local)
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install --upgrade pip
pip install -r requirements.txt
python app.py
```
Visit http://127.0.0.1:5000 and click **Seed** to generate demo data.

## 🔎 Project Structure
```
flask-expense-tracker/
├─ app.py
├─ requirements.txt
├─ templates/
│  ├─ layout.html
│  └─ index.html
└─ docs/
   ├─ screenshot-dashboard.png
   ├─ screenshot-add.png
   └─ screenshot-export.png
```

## 📚 Talking Points
- Server-side aggregation with **Pandas**, front-end charts with **Chart.js**.
- Clean Bootstrap dashboard layout, CSV export, demo seeding.
- Easy next steps: add user auth, budgets/goals, category management.
