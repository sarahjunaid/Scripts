#10K pace calclaution
race_event = "Silicon Valley Turkey Trot 2026"
dist_miles = 6.2
finish_time = 65
target_finish_time = 60
#calculate avg pace in minutes per mile
avg_pace = finish_time / dist_miles
print(avg_pace)
#calulate avg speed in miles per hour
avg_speed = dist_miles / (finish_time / 60)
print(avg_speed)
#Calculate how many minutes you need to improve to reach your target.
time_improve = finish_time - target_finish_time
print(time_improve)
#Calculate the required pace to achieve your target time.
target_pace = target_finish_time / dist_miles
print(target_pace)
#Display the results using f-strings.
print(f"Race: {race_event}")
print(f"Distance: {dist_miles} miles")
print(f"Finish Time: {finish_time: .2f} minutes")
print(f"Average pace: {avg_pace: .2f} min/mile")
print(f"Average speed: {avg_speed: .2f} mph")
print(f"Time improvement needed: {time_improve: .2f} minutes")
print(f"Target pace: {target_pace:.2f} min/mile")
