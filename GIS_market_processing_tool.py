##Scenario: You are developing an automation tool that prepares database names for multiple Render markets.
markets = ["East Texas", "Dallas", "Houston", "San Antonio", "Austin"]

##Business requirements
##Use a for loop to process each market.
##Replace spaces with underscores.
##Generate a database name with the prefix ABC_ and suffix _GIS.
##Print each market and its corresponding database name.
##Print the total number of markets after the loop finishes.

for market in markets:
    clean_market = market.replace(" ", "_")
    print(f"Market: {market}")

    database = f"ABC_{clean_market}_GIS"
    print(f"Database: {database}")

total_no_of_markets = len(markets)
print(f"Total number of markets: {total_no_of_markets}")
    
