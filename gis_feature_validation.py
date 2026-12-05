##Suppose you received multiple GIS records from an external system and need to validate their feature types.
##Business requirements
##1. Create two counters: valid_count and invalid_count, initialized to zero.
##2. Loop through received_features.
##3. Convert each feature type to lowercase.
##4. Check whether it exists in valid_feature_types.
##5. Print the feature type and its validation status.
##6. Increase the appropriate counter.
##7. Print the summary after the loop finishes.

received_features = ["Conduit", "Structure", "Road", "Innerduct",
                     "Building", "Slackloop", "CONDUIT", "Pole"]

valid_feature_types = ("conduit", "structure", "innerduct", "slackloop")

valid_count = 0
invalid_count = 0
total_features = len(received_features)

for feature in received_features:
    clean_feature = feature.lower()
    



    if clean_feature in valid_feature_types:
        result = "Valid"
        valid_count +=1
        
    else:
        result = "Invalid"
        invalid_count +=1
        
    print(f"{clean_feature}: {result}")

print("---GIS feature validation report---")
print(f"Total features: {total_features}")
print(f"Valid features: {valid_count}")
print(f"Invalid features: {invalid_count}")



