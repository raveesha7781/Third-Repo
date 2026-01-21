# Zander
zander_length = float(input('Please enter the length of the zander in (cm) : '))
if zander_length >= 42:
    print('You can keep the fish!!')
else :
    print('Release the fish in to the sea!')
    print('Fish was below limit by', 42 - zander_length )

# Cabin class
cabin_class = str(input('Please enter the cabin class : '))
if cabin_class == 'LUX' :
    print('Upper-Deck cabin with a balcony.')
elif cabin_class == 'A' :
    print('Above the car deck,equipped with a window.')
elif cabin_class == 'B' :
    print('Windowless cabin above the car deck.')
elif cabin_class == 'C' :
    print('Windowless cabin below the car deck.')
else :
    print('Invalid cabin class.')

# Hemoglobin
gender = str(input('Please enter the gender : '))
hemoglobin_value = float(input('Please enter the hemoglobin value (g/l) : '))
if gender == 'female' :
    if hemoglobin_value <= 117 :
        print('Hemoglobin value is low !!')
    elif hemoglobin_value <= 155 :
        print('Hemoglobin value is Normal !!')
    else :
        print('Hemoglobin value is High !!')
if gender == 'male' :
    if hemoglobin_value <= 134 :
        print('Hemoglobin value is low !!')
    elif hemoglobin_value <= 167 :
        print('Hemoglobin value is Normal !!')
    else :
        print('Hemoglobin value is High !!')

# Leap year
year = int(input('Please enter the year : '))
if year % 4 == 0 :
    print('It is a leap Year!!')
elif year %  100 == 0 :
    print('It is a leap Year!!')
elif year % 400 == 0:
    print('It is a leap Year!!')
else :
    print('It is not a leap Year!!')

