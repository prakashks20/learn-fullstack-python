def calculate_net_pay(hourly_rate, hours_worked, tax_rate):
    """
    Calculate the net pay for an employee based on hourly rate, hours worked, and tax rate.

    Parameters:
    hourly_rate (float): The hourly wage of the employee.
    hours_worked (float): The total number of hours worked by the employee.
    tax_rate (float): The tax rate as a decimal (e.g., 0.2 for 20%).

    Returns:
    float: The net pay after taxes.
    """
    if hourly_rate <= 0:
        raise ValueError("hourly_rate must be greater than 0")

    if hours_worked <= 0:
        raise ValueError("hours_worked must be greater than 0")

    if tax_rate < 0 or tax_rate > 1:
        raise ValueError("tax_rate must be between 0 and 1")
    gross_pay = hourly_rate * hours_worked
    taxes = gross_pay * tax_rate
    net_pay = gross_pay - taxes
    return net_pay

try:
    result = calculate_net_pay(50, 40, 0.20)
    assert result == 1600
    print("Test passed!")

except ValueError as e:
    print(f"Error: {e}")

else:
    print(f"Net pay calculated: {result}")  


try:
    result = calculate_net_pay(50, 0, 0.20)
    # print("Test passed!")

except ValueError as error:
    assert str(error) == "hours_worked must be greater than 0"
    print("Invalid-hours test passed!")
else:
    print(f"Net pay calculated: {result}")