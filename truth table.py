# action > = + ^ v -
inputlist = dict()


# потребує обережного вводу рівняння!!!
inputlist['1'] = '(-((P>Q)v(Q>R))^(Pv(-R)))'
inputlist['2'] = '(((P^Q)>(-P))^((Q^(-R))>R))>(P>R)'
inputlist['3'] = '((-(P^Q)>(-P))^((Q^(-R))>R))>((-P)vR)'
inputlist['4'] = '((AvB)^(C^(-B)))'
inputlist['5'] = '((PvQ)^(Q=R))>((-P)vR)'
inputlist['6'] = '(((-R)v(-Q)v(-P))v1)'
inputlist['7'] = '((P^Q)>(PvR))'
inputlist['8'] = '((Q^(Pv(-R)))v((-P)vR))'
inputlist['9'] = '((AvB)>((B>A)>A))'

for key, value in inputlist.items():
    print(f'{key}: {value}')

print('what input?')
i = input(': ')

if i in inputlist.keys():
    inputlist = inputlist[i] 
else:
    print('FATAL')
    exit(0)


list_do = []
list_ = [[]]
act = ['-', '^', 'v', '>', '+', '=']


for i in inputlist:
    if i.isupper() and i not in list_[0]:
        list_[0].append(i)


lens = len(list_[0])
endList = [inputlist for _ in range(2**lens)]


# створення всіх можливих комбінацій
def comb(n):
    if n <= 0:
        return [[]]
    prev_combinations = comb(n - 1)
    new_combinations = [combo + [0] for combo in prev_combinations] + [combo + [1] for combo in prev_combinations]
    return new_combinations

for i in comb(lens):
    list_.append(i)

list_[0].append('0')
list_[0].append('1')

for q in range(2):
    for i in list_[1:]:
        i.append(q)


def whil():
    for index1, en in enumerate(endList):
        start = 0
        end = 0
        if '(' in en:
            while start != len(en):
                if en[start] == '(':

                    for q, i in enumerate(en[start:]):
                        if i == ')':
                            end = q
                            temp = en[start:end]
                            if temp and temp not in list_do and temp[-1] !=')' :
                                list_do.append((temp))

                        elif i == '(':
                            start = q +1
                            continue

                    start += end-start -1

                start +=1
        else:
            for i in act:
                if i in en:
                    if i == '-':
                        temp = '-'+ en[en.index(i)+1]
                        endList[index1] = en.replace(temp, f'({temp})')
                        if temp not in list_do:
                            list_do.append(temp)
                        break

                    elif i == 'v':
                        temp = en[en.index(i)-1]+'v'+ en[en.index(i)+1]
                        endList[index1] = en.replace(temp, f'({temp})')
                        if temp not in list_do:
                            list_do.append(temp)
                        break

                    elif i == '^':
                        temp = en[en.index(i)-1]+'^'+ en[en.index(i)+1]
                        endList[index1] = en.replace(temp, f'({temp})')
                        if temp not in list_do:
                            list_do.append(temp)
                        break


                    elif i == '>':
                        temp = en[en.index(i)-1]+'>'+ en[en.index(i)+1]
                        endList[index1] = en.replace(temp, f'({temp})')
                        if temp not in list_do:
                            list_do.append(temp)
                        break

                    elif i == '+':
                        temp = en[en.index(i)-1]+'+'+ en[en.index(i)+1]
                        endList[index1] = en.replace(temp, f'({temp})')
                        if temp not in list_do:
                            list_do.append(temp)
                        break

                    elif i == '=':
                        temp = en[en.index(i)-1]+'='+ en[en.index(i)+1]
                        endList[index1] = en.replace(temp, f'({temp})')
                        if temp not in list_do:
                            list_do.append(temp)
                        break


def cycle():
    count = 0
    for example in list_do:
        for i in act:
            if i in example:
                if i == '>':
                    ifthen(example)
                elif i == '-':
                    reverse_(example)
                elif i == 'v':
                    but(example)
                elif i == '^':
                    orr(example)
                elif i == '=':
                    Equivalence(example)
                elif i == '+':
                    orelse(example)

                count += 1

    return count

#//////////////////////

# оператори
def but(string):
    if string not in list_[0]:
        ind1 = list_[0].index(string[0])
        ind2 = list_[0].index(string[2])
        list_[0].append(string)

        for i in list_[1:]:
            if i[ind1] == 1 or i[ind2] == 1:
                i.append(1)
            else:
                i.append(0)

def ands(string):
    if string not in list_[0]:
        ind1 = list_[0].index(string[0])
        ind2 = list_[0].index(string[2])
        list_[0].append(string)

        for i in list_[1:]:
            if i[ind1] == i[ind2]:
                i.append(1)
            else:
                i.append(0)

def ifthen(string):
    if string not in list_[0]:

        ind1 = list_[0].index(string[0])
        ind2 = list_[0].index(string[2])
        list_[0].append(string)

        for i in list_[1:]:
            if i[ind1] > i[ind2]:
                i.append(0)
            else:
                i.append(1)

def reverse_(string):
    if string not in list_[0]:
        ind1 = list_[0].index(string[1])
        list_[0].append(string)

        for i in list_[1:]:
            if i[ind1]:
                i.append(0)
            else:
                i.append(1)

def orr(string):
    if string not in list_[0]:
        ind1 = list_[0].index(string[0])
        ind2 = list_[0].index(string[2])
        list_[0].append(string)

        for i in list_[1:]:
            if i[ind1] == 1 and i[ind2] == 1:
                i.append(1)
            else:
                i.append(0)

def orelse(string):
    if string not in list_[0]:
        ind1 = list_[0].index(string[0])
        ind2 = list_[0].index(string[2])
        list_[0].append(string)

        for i in list_[1:]:
            if i[ind1] != i[ind2]:
                i.append(1)
            else:
                i.append(0)

def Equivalence(string):
    if string not in list_[0]:
        ind1 = list_[0].index(string[0])
        ind2 = list_[0].index(string[2])
        list_[0].append(string)

        for i in list_[1:]:
            if i[ind1] == i[ind2]:
                i.append(1)
            else:
                i.append(0)


#/////////////////////////

def replacement():
    for q, g in enumerate(endList):
        for i in list_do:
            if i in g:
                t = list_[0].index(i)
                g = g.replace(f'({i})', str(list_[q+1][t]))
        endList[q] = g


def start():
    global list_do
    whil()
    cycle()
    replacement()
    # print(endList)
    # print(list_do)
    list_do = []


#end- ---------------------------------------------------

def fix():
    global list_

    ind = list_[0].index('0')
    for i in list_:
        i.pop(ind)
    ind = list_[0].index('1')
    for i in list_:
        i.pop(ind)

    for i in list_[0][::-1]:
        if len(i) == 3:
            if i[0] in ['1', '0'] and i[-1] in ['1', '0']:
                ind = list_[0].index(i)
                for i in list_:
                    i.pop(ind)

        elif len(i) >3 and i!= 'result':
            ind = list_[0].index(i)
            for q in list_:
                q.pop(ind)



for i in range(5):
    start()


#added result
list_[0].append('result')
for ind, i in enumerate(list_[1:]):
    i.append(endList[ind])


print(inputlist)
# for row in list_:
#     for item in row:
#         print(item, end='\t')
#     print()


fix()

for row in list_:
    for item in row:
        print(item, end='\t')
    print()

