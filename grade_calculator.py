print('Student Grade Calculator')
name = input('Enter name: ')
marks = int(input('Enter marks (0-100): '))
if marks >= 90:
    grade = 'A+'
elif marks >= 75:
    grade = 'A'
elif marks >= 60:
    grade = 'B'
elif marks >= 45:
    grade = 'C'
else:
    grade = 'Fail'
print(f'\nStudent: {name}')
print(f'Marks: {marks}')
print(f'Grade: {grade}')
