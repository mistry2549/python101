person=int(input("How many person: "))
print(f'Enter score(0-100) and name for {person} person')

n=0
stname=[]
scorest=[]
grade=[]
dict_grade={}

for i in range(1,person+1):
    n+=1
    name=input(f'Enter name {n}: ')
    stname.append(name)
    score=int(input(f'Enter socre {n}: '))
    scorest.append(score)

    if score >= 80:
        gradeper='A'
        grade.append(gradeper)
    elif 70<= score <= 79:
        gradeper='B'
        grade.append(gradeper)
    elif 60<= score <= 69:
        gradeper='C'
        grade.append(gradeper)
    elif 50<= score <= 59:
        gradeper='D'
        grade.append(gradeper)
    else:
        gradeper='F'
        grade.append(gradeper)

    dict_grade[name] = score

print(f'Student name = {stname}')
print(f'Student score = {scorest}')
print(f'Student grade = {grade}')
max_item = max(dict_grade.items(), key=lambda x: x[1])
min_item = min(dict_grade.items(), key=lambda x: x[1])
print(f'Max score = {max_item[0]} : {max_item[1]}')
print(f'Min score = {min_item[0]} : {min_item[1]}')

a=sum(scorest)/len(scorest)
print('Averange score = %.2f'% a)





    
