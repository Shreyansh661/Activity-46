weather = (1,0,0,0,1,1,1,1,0,1,0)
if weather.count(1) > weather.count(0):
    print("The weather will be bad")
else:
    print("The weather will be good")
print(weather.count(1))
print(weather.count(0))