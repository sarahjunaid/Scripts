##Scenario:You are developing an automation tool that receives GIS files from different customers.
##Before processing a file, the tool must determine whether it meets the required naming convention and file format.

customer_name = input("Enter customer name: ")
file_name = input("Enter filename: ")

##Remove leading and trailing spaces from both inputs.
clean_customer_name = customer_name.strip()
clean_file_name = file_name.strip()

##Convert the customername to uppercase
upper_customer_name = clean_customer_name.upper()

##Convert the filename to lowercase
lower_filename = clean_file_name.lower()

##Validate whether the file name starts with gis_
valid_file_name = lower_filename.startswith("gis_")

##Validate whether the file name ends with .csv or .json
format_file_name = lower_filename.endswith(".csv") or lower_filename.endswith(".json")

if valid_file_name and format_file_name:
    result = "Accepted"
else:
    result = "Rejected"

print(f"---GIS file validation report---")
print(f"Customer name: {upper_customer_name}")
print(f"file name: {lower_filename}")
print(f"Result: {result}")



                      
