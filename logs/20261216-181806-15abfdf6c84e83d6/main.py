
name=input()
namsinh=int((input().split('-'))[2])
year=int(input())
if(year-namsinh<0):
  print(f"Calculated age is negative ({year-namsinh})!")
else:
  print(f"{{'name': '{name}', 'age': {year-namsinh}}}")