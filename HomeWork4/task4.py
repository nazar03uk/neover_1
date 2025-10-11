from datetime import datetime, timedelta

def get_upcoming_birthdays(users):
    today = datetime.today().date() 
    upcoming = []

    for user in users:
        birthday = datetime.strptime(user["birthday"], "%Y.%m.%d").date()
        birthday_this_year = birthday.replace(year=today.year)

        if birthday_this_year < today:
            print(f"{user['name']}: День народження вже був у цьому році, переносимо на наступний рік")
            birthday_this_year = birthday_this_year.replace(year=today.year + 1)

        delta_days = (birthday_this_year - today).days

        if 0 <= delta_days <= 7:
            congrat_date = birthday_this_year

            if congrat_date.weekday() == 5:
                print(f"{user['name']}: День народження випадає на суботу, переносимо на понеділок")
                congrat_date += timedelta(days=2)
            elif congrat_date.weekday() == 6:
                print(f"{user['name']}: День народження випадає на неділю, переносимо на понеділок")
                congrat_date += timedelta(days=1)

            upcoming.append({
                "name": user["name"],
                "congratulation_date": congrat_date.strftime("%Y.%m.%d")
            })
        else:
            print(f"{user['name']}: День народження не входить у наступні 7 днів")

    return upcoming

users = [
    {"name": "John Doe", "birthday": "1985.10.12"},
    {"name": "Jane Smith", "birthday": "1990.10.18"},
    {"name": "Alice Brown", "birthday": "2000.10.15"}
]

upcoming_birthdays = get_upcoming_birthdays(users)
print("Список привітань на цьому тижні:", upcoming_birthdays)
