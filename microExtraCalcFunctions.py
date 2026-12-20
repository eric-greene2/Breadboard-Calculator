def findCurP(pList):
    i = 0
    j = 0
    if len(pList)>0:
        lowest = pList[0][1]-pList[0][0]
        for items in pList:
            if(lowest >= (pList[i][1]-pList[i][0])):
                j = i
            i = i+1
    if(len(pList)>0):
        return pList[j]
    else:
        return 'empty pList'
            
def parenthesisBreakdown(item, pList):
    stack = []
    for i in range(len(item)):
        if item[i] == '(':
            stack.append(i)
        elif item[i] == ')':
            if stack:
                pList.append((stack.pop(), i))
            else:
                raise ValueError("Unmatched closing parenthesis at index {}".format(i))
    if stack:
        raise ValueError("Unmatched opening parenthesis at index {}".format(stack[-1]))
    return pList
    
def solve(y1):

    y1.createList()
    parenthesisBreakdown(y1.manipulateList, y1.pList)
    y1.manipulateList
    if(len(y1.pList)==0):
        y1.pemdasHelper(y1.manipulateList)
    y1.manipulateList


    while('(' in y1.manipulateList):
        y1.pList = []
        parenthesisBreakdown(y1.temp, y1.pList)
        curSection = findCurP(y1.pList)
        y1.temp = y1.manipulateList.copy()
        parenthesisBreakdown(y1.temp, y1.pList)
        curSection = findCurP(y1.pList)
        y1.temp[curSection[0]+1:curSection[1]]
        #print(y1.pemdasHelper())
        curSection = findCurP(y1.pList)
        curSection[0], curSection[1]
        y1.temp[curSection[0]+1:curSection[1]]
        y1.basicSolve(y1.temp[curSection[0]+1:curSection[1]])
        y1.temp[curSection[0]+1:curSection[1]]
        part = y1.pemdasHelper(y1.temp[curSection[0]+1:curSection[1]])
        y1.temp.insert(curSection[0], y1.basicSolve(part))
        curSection = findCurP(y1.pList)
        for elements in y1.temp[curSection[0]:curSection[1]+1]:
            y1.temp.pop(curSection[0]+1)
        y1.manipulateList = y1.temp

    y1.pemdasHelper(y1.manipulateList)
    return y1.basicSolve(y1.manipulateList)
    