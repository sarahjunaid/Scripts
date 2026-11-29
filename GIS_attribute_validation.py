##Scenario: You receive GIS construction data from multiple markets.
##The attribute values are inconsistent, and you need to standardize them before loading the data into SQL Server.

market_name = input("Enter market name: ")
prj_ids = input("Enter project id: ")
feature_type = input("Enter feature type: ")
const_status = input("Enter construction status: ")

## clean attributes
clean_market = market_name.strip().title()
upper_prj_ids = prj_ids.strip().upper()
lower_feature_type = feature_type.strip().lower()
const_status = const_status.strip().title()

##Generate database name
db_name = clean_market.replace(" ","_")
db_name_corr = f"ABC_{db_name}_2026"

##Validate the project id
valid_prj_id = upper_prj_ids.startswith("PRJ-")

##Valid feature type
valid_feature_type = lower_feature_type == "conduit" or lower_feature_type == "structure"

##Valid construction status
valid_const_status = const_status == "Completed" or const_status == "Pending" or const_status == "In Progress"

if valid_prj_id and valid_feature_type and valid_const_status:
    validation_status = "Valid Record"
else:
    validation_status = "Invalid Record"




    
print(f"---GIS attribute validation report---")
print(f"Market:{clean_market}")
print(f"Database:{db_name_corr}")
print(f"Project ID:{upper_prj_ids}")
print(f"Feature type:{lower_feature_type}")
print(f"Construction status: {const_status}")
print(f"Validation status: {validation_status}")

