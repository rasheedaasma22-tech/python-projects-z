import keyword

person_name = input("enter your name: ")
goal_name = input("enter one skill you want to get better at:")
target_month = input("enter the month you want to reach it by:")
daily_minutes = 30
print("\nmy personal goal plan\n")
print("name:", person_name)
print("goal:", goal_name)
print("target month:", target_month)
print("daily practice:", daily_minutes, "minutes")
print("status:", end=" ")
print("not started")
print("reminder:", end=" - ")
print("practise every day")
print("in one sentence:")
print(
    person_name,
    "will practice",
    goal_name,
    "for",
    daily_minutes,
    " minutes every day until",
    target_month,
)
print(keyword.kwlist)
