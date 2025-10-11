from datetime import datetime

def get_days_from_today(date_str):
    try:
        date_obj = datetime.strptime(date_str, "%Y-%m-%d").date()
        today = datetime.today().date()
        delta = today - date_obj
        return delta.days
    except ValueError:
        print("Невірний формат дати. Використовуйте 'РРРР-ММ-ДД'.")
        return None
example_date = "2025-10-09"
days = get_days_from_today(example_date)
print(f"Від сьогодні до {example_date} пройшло {days} днів")