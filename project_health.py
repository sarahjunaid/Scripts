##developing a tool for an engineering manager to monitor project budgets.
##The manager wants to determine whether a project is financially on track.

project_name = input("Enter a project name: ")
approved_budget = float(input("Enter approved budget: "))
actual_expenditure = float(input("Enter actual expenditure: "))

##Business requirements: calculate the Remaining budget, percentage of budget utilized, actual budget status.




if approved_budget <= 0 or actual_expenditure < 0:
    print(f"Invalid input. Please enter valid budget values")
else:
    remaining_budget = approved_budget - actual_expenditure
    budget_utilized = actual_expenditure / approved_budget * 100
    
    if budget_utilized > 100:
         project_status = "Over Budget"

    elif budget_utilized >= 90 and budget_utilized <= 100:
        project_status = "At Risk"
    elif budget_utilized >= 75 and budget_utilized < 90:
        project_status = "Monitor"
    else:
        project_status = "On Track"


    

    print(f"----project health report---")
    print(f"Project: {project_name}")
    print(f"Approved budget: ${approved_budget:.2f}")
    print(f"Actual expenditure: ${actual_expenditure:.2f}")
    print(f"Remaining budget: ${remaining_budget:.2f}")
    print(f"Budget utilized: {budget_utilized:.2f}%")
    print(f"Project status: {project_status}")







                    
