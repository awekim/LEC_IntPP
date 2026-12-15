temp = float(input("Insert temperature: "))
temp_type = input("Insert unit of temperature(Celsius, Farenheit): ")

if temp_type == "Celsius" :
    newTemp = (temp*1.8) + 32
    print(temp, "degrees", temp_type, " and ", newTemp, " degrees Farenheit.")
elif temp_type == "Farenheit" :
    newTemp = (temp-32)/1.8
    print(temp, "degrees", temp_type, " and ", newTemp, " degrees Celsius.")

