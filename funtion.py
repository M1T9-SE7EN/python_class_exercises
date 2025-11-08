def BMI():
  user_name=input('username :')
  age=int(input('Age :'))
  weight=float(input('weight :'))
  heigth= float(input('height :'))
  BMI=weight/(heigth*heigth)
  return BMI

BMI()

def BMR(gender):
  user_name=input('username :')
  age=int(input('Age :'))
  weight=float(input('weight :'))
  heigth= float(input('height :'))
  if gender == 'man':
    BMR=(10*weight)+(6.25*heigth)-(5*age)+5
  elif gender == 'woman':
    BMR=(10*weight)+(6.25*heigth)-(5*age)-161
  else:
    print("invalid input")
  return BMR
print(BMR('man'))