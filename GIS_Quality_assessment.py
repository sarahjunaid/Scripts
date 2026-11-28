##Scenario: You are performing QA/QC on a GIS dataset and need to determine whether the dataset is ready for delivery to a client.
db_name = input("Enter a database name: ")
total_no_of_features = int(input("Enter total number of features: "))
num_of_invalid_features = int(input("Enter inavlid number features: "))

##Calculate the number of valid features, error percentage, and data accuracy percentage.
valid_features = total_no_of_features - num_of_invalid_features
error_percentage = num_of_invalid_features / total_no_of_features *100
accuracy_percentage = valid_features / total_no_of_features * 100

if accuracy_percentage >= 99:
    qa_status = "Approved"
    
elif accuracy_percentage >= 95:
    qa_status = "Minor corrections required"
elif accuracy_percentage >= 90:
    qa_status = "Major corrections required"
else:
    qa_status = "Rejected"
    

print(f"----GIS Quality Assessment Report---")

print(f"Database: {db_name}")
print(f"Total features: {total_no_of_features}")
print(f"Valid features: {valid_features}")
print(f"Error Percentage: {error_percentage:.2f}%")
print(f"Accuracy: {accuracy_percentage:.2f}%")
print(f"QA/QC status: {qa_status}")

