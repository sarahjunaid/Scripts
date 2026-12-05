##tuple
feature_types = ("conduit", "structure", "innerduct", "slackloop")
feature_type_user = input("Enter feature type name: ")

##removespace and lower
clean_feature_type = feature_type_user.strip()
lower_feature_type = clean_feature_type.lower()

if lower_feature_type in feature_types:
    result = "Valid feature type"
else:
    result = "Invalid feature type"

total_no_of_feature_types = len(feature_types)



print(lower_feature_type)
print(result)
print(total_no_of_feature_types)
print(feature_types)
print(feature_types[0])
print(feature_types[-1])


