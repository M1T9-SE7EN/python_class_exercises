
user_name=input('username :')
age=int(input('Age :'))
weight=float(input('weight :'))
heigth= float(input('height :'))

def BMI():
  Bmi_value=weight/(heigth*heigth)
  return f'{user_name} your  BMI is {Bmi_value}'

def BMR(gender):
  if gender == 'man':
    Bmr_value=(10*weight)+(6.25*heigth)-(5*age)+5
  elif gender == 'woman':
    Bmr_value=(10*weight)+(6.25*heigth)-(5*age)-161
  else:
    print("invalid input")
  return f'{user_name} your BMR with age {age} , weight {weight} and height {heigth} is : {Bmr_value}'
