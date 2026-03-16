
def calculate_salary(country, gross_salary):

    if country == "India":
        deduction = gross_salary * 0.10
    elif country == "United States":
        deduction = gross_salary * 0.12
    else:
        deduction = 0

    net_salary = gross_salary - deduction

    return {
        "gross_salary": gross_salary,
        "deduction": deduction,
        "net_salary": net_salary
    }
