#from sympy import symbols, simplify, Eq, solve
#from sympy.parsing.sympy_parser import parse_expr
from microExtraCalcFunctions import findCurP, parenthesisBreakdown

breakdown = []
class Algebra:
    
    def __init__(self,equation):
        self.equation = equation.replace(" ", "") #Get rid of white space
        self.pList = []
        self.nested = False
        self.manipulateList = []
        self.partList = []
        self.symbolList = []
        self.temp = []
        
    def __str__(self):
        return self.equation
    
    def nestedCheck(self): #Returns true if nested, false otherwise
        cur = ''
        for elements in self.equation:
            if(elements == '('):
                if(cur == 'open'):
                    self.nested = True
                    return True
                cur = 'open'
            if(elements == ')'):
                if(cur == 'close'):
                    self.nested = True
                    return True
                cur = 'close'
        self.nested = False
        return False
    
    def createList(self): #Need to add priority for nested parenthesis, tokenizer
        i = 0
        moves = 0
        temp = []
        shifts = 0
        temp.append(self.equation[0])
        for i in range (1, len(self.equation)-1):
            if(self.equation[i] == '(' and self.equation[i-1].isdigit()):
                temp.append('*')
                temp.append('(')
            elif(self.equation[i] == ')' and self.equation[i+1].isdigit()):
                temp.append(')')
                temp.append('*')
            elif(self.equation[i] == ')' and self.equation[i+1] == '('):
                temp.append(')')
                temp.append('*')
            else:
                temp.append(self.equation[i])
        temp.append(self.equation[len(self.equation)-1])
        #Add all values and account for implicit multiplication
                
        i = 0
        self.manipulateList = temp
        combinedList = []
        while(i < len(self.manipulateList)): #Combine digits and decimal points and variables together to create full numbers
            if(self.manipulateList[i].isdigit() or self.manipulateList[i].isalpha() or self.manipulateList[i] == "."):
                num = self.manipulateList[i]
                while (i + 1 < len(self.manipulateList)) and (self.manipulateList[i + 1].isdigit() or self.manipulateList[i + 1].isalpha() or self.manipulateList[i+1] == "."):
                    i += 1
                    num += self.manipulateList[i]
                combinedList.append(num)
            else:
                combinedList.append(self.manipulateList[i])
            i += 1

        self.manipulateList = combinedList
        
        return self.manipulateList
    
    def makeExponentMultiplication(self): #Scary
        pass
    
    def countSymbols(self): #Counts addition, subtraction, multiplication, and divison symbols
        i = 0
        total = 0
        for elements in self.manipulateList:
            if(elements == '+' or elements == '-' or elements == '*' or elements == '/'):
                total = total+1
            i = i+1
        return total
    
    def findSymbols(self): #Creates a list with the locations of addition, subtraction, multiplication, and division symbols
        i = 0
        location = []
        for elements in self.manipulateList:
            if(elements == '+' or elements == '-' or elements == '*' or elements == '/'):
                location.append(i)
            i = i+1
        return location
    
    def pemdasHelper(self, currentItem): #Helper function for basicSolve
        #self.pList
        i = 0
        j = 0
        k = 0
        temp = currentItem
        tempStart = 0
        tempEnd = 0

        
        findCurP(self.pList)
        
        while(i < len(currentItem)):
            if(currentItem[i] == '_'):
                currentItem.pop(i)
                currentItem.insert(i, '-1')
                currentItem.insert(i, '*')
            i = i+1

        i = 0    
        while(i < len(currentItem)):
            if(currentItem[i] == '^'):
                currentItem[i-1] = float(currentItem[i-1])
                currentItem[i-1] = pow(currentItem[i-1], float(currentItem[i+1]))
                currentItem.pop(i)
                currentItem.pop(i)
            i = i+1
        i = 0
        j = 0
        while(i < len(currentItem)):
            if(currentItem[i] == '*' or currentItem[i] == '/'):
                if(currentItem[i] == '*'):
                    
                    currentItem[i-1] = float(currentItem[i-1])
                    currentItem[i-1] *= float(currentItem[i+1])
                    currentItem.pop(i)
                    currentItem.pop(i)
                    i = i-2
                else:
                    currentItem[i-1] = float(currentItem[i-1])
                    currentItem[i-1] /= float(currentItem[i+1])
                    currentItem.pop(i)
                    currentItem.pop(i)
                    i = i-2
            i = i+1


        return currentItem
    
    def basicSolve(self, item): #USE AFTER PEMDAS ORGANIZER ALWAYS
        i = 0
        total = float(item[0])  
        i = 1  
        j = 0
        for elements in item:
            if(item[j] == '-'):
                total -= float(item[j+1])
            j = j+1
        j = 0
        for elements in item:
            if(item[j] == '+'):
                total += float(item[j+1])
            j = j+1

        return total
    


