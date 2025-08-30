from datetime import date


def main():
    birth_date = input("Date of Birth (YYYY-MM-DD): ")
    birth_date = check_date_input(birth_date)
    today_date = date.today()
    print(f"Date of Birth: {birth_date}")
    print(f"Current Date: {today_date}")
    birth_date = date.fromisoformat(birth_date)
    minutes = calculate_minutes(birth_date, today_date)
    words = p.number_to_words(minutes)
    print(f"{words} minutes")


def check_date_input(date):
    pattern = r"^[1-2][0-9]{3}-([0][1-9])|([1][0-2])-([0][1-9]|[1-2][0-9]|[3][0-1])$"
    if matches := re.search(pattern, date):
        return date
    else:
        sys.exit("Invalid date format. Please enter your date of birth in YYYY-MM-DD format.")


def calculate_minutes(start_date, end_date):
    difference = end_date - start_date
    total_seconds = int(difference.total_seconds())
    minutes = total_seconds // 60
    return minutes



if __name__ == "__main__":
    main()
