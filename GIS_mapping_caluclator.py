###A GIS technician needs to estimate the time and cost of digitizing features for a project.
project_name = input("Enter project name: ")
features_count = int(input("Enter Total number of features: "))
features_created_per_hour = float(input("Enter number of features digitized per hour: "))
hourly_labor_rate = float(input("Enter hourly labor rate: "))

##Project name
print(f"Project name is: {project_name}")

## Calculate Estimated hours
estimated_hours = features_count / features_created_per_hour
print(f"Estimated_hours: {estimated_hours:.2f} per hours")

## Calculate the estimated cost
estimated_cost = estimated_hours * hourly_labor_rate
print(f"Estimated_cost: ${estimated_cost:.2f}")

## Calulate Estimated working days
estimated_working_days = estimated_hours /8
print(f"Estimated working days: {estimated_working_days:.2f}")

###If estimated working days are greater than 5, print "Project requires more than one working week."
###Otherwise, print "Project can be completed within one working week."

if estimated_working_days > 5:
    print("Project requires more than one working week")

else:
    print("Project can be completed within one week")

    


