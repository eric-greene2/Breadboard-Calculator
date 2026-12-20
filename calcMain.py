from microAlgebraClass import Algebra
from microExtraCalcFunctions import findCurP, parenthesisBreakdown
from machine import Pin, I2C
import ssd1306
import math
import utime

itemsList = []
traverseItem = ''
traverseNum = 0

def graphMenu():
    global y1buildString, y2buildString, y3buildString, traverseButton, zeroOne, twoThree, fourFive, sixSeven, eightNine, secondButton, secondMode, enterButton, deleteButton, traverseButton, secondMode, buildString, plusMinus, multiplyDivide, openPcloseP
    oled.fill(0)
    scroller = 0
    buildString = ''
    y1buildString = ''
    y2buildString = ''
    y3buildString = ''
    
    
    while True:
        if(secondButton.value() == 0):
            if(secondMode):
                secondMode = False
                utime.sleep(0.2)
            else:
                secondMode = True
                utime.sleep(0.2)
        utime.sleep(0.1)
        
        if(secondMode):
            secondLightIndicator.value(1)
        if(not secondMode):
            secondLightIndicator.value(0)
        if(zeroOne.value() == 0):
            if(secondMode):
                if(scroller == 0):
                    y1buildString = y1buildString + '0'
                    utime.sleep(0.15)
                elif(scroller == 1):
                    y2buildString = y2buildString + '0'
                    utime.sleep(0.15)
                else:
                    y3buildString = y3buildString + '0'
                    utime.sleep(0.15)
            else:
                if(scroller == 0):
                    y1buildString = y1buildString + '1'
                    utime.sleep(0.15)
                elif(scroller == 1):
                    y2buildString = y2buildString + '1'
                    utime.sleep(0.15)
                else:
                    y3buildString = y3buildString + '1'
                    utime.sleep(0.15)
        if(twoThree.value() == 0):
            if(secondMode):
                if(scroller == 0):
                    y1buildString = y1buildString + '2'
                    utime.sleep(0.15)
                elif(scroller == 1):
                    y2buildString = y2buildString + '2'
                    utime.sleep(0.15)
                else:
                    y3buildString = y3buildString + '2'
                    utime.sleep(0.15)
            else:
                if(scroller == 0):
                    y1buildString = y1buildString + '3'
                    utime.sleep(0.15)
                elif(scroller == 1):
                    y2buildString = y2buildString + '3'
                    utime.sleep(0.15)
                else:
                    y3buildString = y3buildString + '3'
                    utime.sleep(0.15)
        if(fourFive.value() == 0):
            if(secondMode):
                if(scroller == 0):
                    y1buildString = y1buildString + '4'
                    utime.sleep(0.15)
                elif(scroller == 1):
                    y2buildString = y2buildString + '4'
                    utime.sleep(0.15)
                else:
                    y3buildString = y3buildString + '4'
                    utime.sleep(0.15)
            else:
                if(scroller == 0):
                    y1buildString = y1buildString + '5'
                    utime.sleep(0.15)
                elif(scroller == 1):
                    y2buildString = y2buildString + '5'
                    utime.sleep(0.15)
                else:
                    y3buildString = y3buildString + '5'
                    utime.sleep(0.15)
        if(sixSeven.value() == 0):
            if(secondMode):
                if(scroller == 0):
                    y1buildString = y1buildString + '6'
                    utime.sleep(0.15)
                elif(scroller == 1):
                    y2buildString = y2buildString + '6'
                    utime.sleep(0.15)
                else:
                    y3buildString = y3buildString + '6'
                    utime.sleep(0.15)
            else:
                if(scroller == 0):
                    y1buildString = y1buildString + '7'
                    utime.sleep(0.15)
                elif(scroller == 1):
                    y2buildString = y2buildString + '7'
                    utime.sleep(0.15)
                else:
                    y3buildString = y3buildString + '7'
                    utime.sleep(0.15)
        if(eightNine.value() == 0):
            if(secondMode):
                if(scroller == 0):
                    y1buildString = y1buildString + '8'
                    utime.sleep(0.15)
                elif(scroller == 1):
                    y2buildString = y2buildString + '8'
                    utime.sleep(0.15)
                else:
                    y3buildString = y3buildString + '8'
                    utime.sleep(0.15)
            else:
                if(scroller == 0):
                    y1buildString = y1buildString + '9'
                    utime.sleep(0.15)
                elif(scroller == 1):
                    y2buildString = y2buildString + '9'
                    utime.sleep(0.15)
                else:
                    y3buildString = y3buildString + '9'
                    utime.sleep(0.15)
        if(negativeDecimal.value() == 0):
            if(secondMode):
                if(scroller == 0):
                    y1buildString = y1buildString + '_'
                    utime.sleep(0.15)
                elif(scroller == 1):
                    y2buildString = y2buildString + '_'
                    utime.sleep(0.15)
                else:
                    y3buildString = y3buildString + '_'
                    utime.sleep(0.15)
            else:
                if(scroller == 0):
                    y1buildString = y1buildString + '.'
                    utime.sleep(0.15)
                elif(scroller == 1):
                    y2buildString = y2buildString + '.'
                    utime.sleep(0.15)
                else:
                    y3buildString = y3buildString + '.'
                    utime.sleep(0.15)
        if(plusMinus.value() == 0):
            if(secondMode):
                if(scroller == 0):
                    y1buildString = y1buildString + '-'
                    utime.sleep(0.15)
                elif(scroller == 1):
                    y2buildString = y2buildString + '-'
                    utime.sleep(0.15)
                else:
                    y3buildString = y3buildString + '-'
                    utime.sleep(0.15)
            else:
                if(scroller == 0):
                    y1buildString = y1buildString + '+'
                    utime.sleep(0.15)
                elif(scroller == 1):
                    y2buildString = y2buildString + '+'
                    utime.sleep(0.15)
                else:
                    y3buildString = y3buildString + '+'
                    utime.sleep(0.15)
        if(multiplyDivide.value() == 0):
            if(secondMode):
                if(scroller == 0):
                    y1buildString = y1buildString + '/'
                    utime.sleep(0.15)
                elif(scroller == 1):
                    y2buildString = y2buildString + '/'
                    utime.sleep(0.15)
                else:
                    y3buildString = y3buildString + '/'
                    utime.sleep(0.15)
            else:
                if(scroller == 0):
                    y1buildString = y1buildString + '*'
                    utime.sleep(0.15)
                elif(scroller == 1):
                    y2buildString = y2buildString + '*'
                    utime.sleep(0.15)
                else:
                    y3buildString = y3buildString + '*'
                    utime.sleep(0.15)
        if(openPcloseP.value() == 0):
            if(secondMode):
                if(scroller == 0):
                    y1buildString = y1buildString + ')'
                    utime.sleep(0.15)
                elif(scroller == 1):
                    y2buildString = y2buildString + ')'
                    utime.sleep(0.15)
                else:
                    y3buildString = y3buildString + ')'
                    utime.sleep(0.15)
            else:
                if(scroller == 0):
                    y1buildString = y1buildString + '('
                    utime.sleep(0.15)
                elif(scroller == 1):
                    y2buildString = y2buildString + '('
                    utime.sleep(0.15)
                else:
                    y3buildString = y3buildString + '('
                    utime.sleep(0.15)
        if(exponentGraph.value() == 0):
            if(secondMode):
                if(scroller == 0):
                    y1buildString = y1buildString + '^'
                    utime.sleep(0.15)
                elif(scroller == 1):
                    y2buildString = y2buildString + '^'
                    utime.sleep(0.15)
                else:
                    y3buildString = y3buildString + '^'
                    utime.sleep(0.15)
        if(enterButton.value() == 0):
            if(scroller == 0):
                graph(y1buildString, -20, 20)
            elif(scroller == 1):
                graph(y2buildString, -20, 20)
            else:
                graph(y3buildString, -20, 20)
        if(deleteButton.value() == 0):
            if(secondMode):
                if(scroller == 0):
                    y1buildString = y1buildString + 'X'
                elif(scroller == 1):
                    y2buildString = y2buildString + 'X'
                else:
                    y3buildString = y3buildString + 'X'
            else:
                if(scroller == 0):
                    y1buildString = y1buildString[0:len(y1buildString)-1]
                    utime.sleep(0.1)
                elif(scroller == 1):
                    y2buildString = y2buildString[0:len(y2buildString)-1]
                    utime.sleep(0.1)
                else:
                    y3buildString = y3buildString[0:len(y3buildString)-1]
                    utime.sleep(0.1)
                oled.fill(0)
        if(exponentGraph.value() == 0):
            if(not(secondMode)):
                oled.fill(0)
                utime.sleep(0.01)
                break
                
                
        oled.text("y1:  ______________________",0,2)
        oled.text(y1buildString,42,0)
        if(scroller == 0):
            oled.text("->",23,2)
        oled.text("y2:  ______________________",0,17)
        oled.text(y2buildString,42,15)
        if(scroller == 1):
            oled.text("->",23,17)
        oled.text("y3:  ______________________",0,32)
        oled.text(y3buildString,42,30)
        if(scroller == 2):
            oled.text("->",23,32)
        oled.show()
        
        if(traverseButton.value() == 0):
            if(secondMode):
                scroller = scroller-1
                if(scroller < 0):
                    scroller = 2
                utime.sleep(.2)

            else:
                scroller = scroller+1
                if(scroller >= 3):
                    scroller = 0
                utime.sleep(.2)
            oled.fill(0)
                
def substituteX(buildString, curX):
    buildString = str(buildString)
    newString = ''
    for i in range(0, len(buildString)):
        if(buildString[i] == 'X'):
            newString = newString + '(' + str(curX) + ')'         
        else:
            newString = newString + buildString[i]
    return newString



def solve(y1):
    if(str(y1).isdigit()):
        return str(y1)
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

def prepareForSolve(expr):
    # Replace '(_' with '(-' for unary negatives
    expr = expr.replace('-', '_')
    # Also handle leading underscore
    if expr.startswith('_'):
        expr = '-' + expr[1:]
    return expr

def graph(yString, beginning, end):
    global scroller, y1buildString, y2buildString, y3buildString
    temp = []
    current = ''
    i = 0
    x = beginning
    oled.fill(0)
    printThing = ''
    oled.line(0, 32, 128, 32, 1)
    oled.line(64, 64, 64, 0, 1)
    # CONFIG
    x_scale = 4     # how many pixels per x unit
    y_scale = 4     # how many pixels per y unit
    x_origin = 64   # center of the screen horizontally
    y_origin = 32   # center vertically
    for i in range(beginning, end + 1):
        # Vertical ticks and grid lines
        x_pixel = x_origin + i * x_scale
        if 0 <= x_pixel < 128:
            if i != 0:
                if i % 5 == 0:
                    oled.line(x_pixel, 28, x_pixel, 39, 1)  # emphasized vertical grid line
                else:
                    oled.line(x_pixel, y_origin - 1, x_pixel, y_origin + 1, 1)  # small tick mark

        # Horizontal ticks and grid lines
        y_pixel = y_origin - i * y_scale
        if 0 <= y_pixel < 64:
            if i != 0:
                if i % 5 == 0:
                    oled.line(58, y_pixel, 70, y_pixel, 1)  # emphasized horizontal grid line
                else:
                    oled.line(x_origin - 1, y_pixel, x_origin + 1, y_pixel, 1)


    # Graphing loop
    if(len(y1buildString)>0):
        while x < end:
            x += 0.25
            current = substituteX(y1buildString, x)
            current = prepareForSolve(str(current).strip())
            printThing = solve(Algebra(current))
            
            x_pix = int(x * x_scale) + x_origin
            y_pix = y_origin - round(float(printThing) * y_scale)

            if 0 <= x_pix < 128 and 0 <= y_pix < 64:
                oled.pixel(x_pix, y_pix, 1)
            oled.show()
    x = beginning
    if(len(y2buildString)>0):
        while x < end:
            x += 0.25
            current = substituteX(y2buildString, x)
            current = prepareForSolve(str(current).strip())
            printThing = solve(Algebra(current))
            x_pix = int(x * x_scale) + x_origin
            y_pix = y_origin - round(float(printThing) * y_scale)

            if 0 <= x_pix < 128 and 0 <= y_pix < 64:
                oled.pixel(x_pix, y_pix, 1)
            oled.show()
    x = beginning 
    if(len(y3buildString)>0):
        while x < end:
            x += 0.25
            current = substituteX(y3buildString, x)
            current = prepareForSolve(str(current).strip())
            printThing = solve(Algebra(current))
            x_pix = int(x * x_scale) + x_origin
            y_pix = y_origin - round(float(printThing) * y_scale)

            if 0 <= x_pix < 128 and 0 <= y_pix < 64:
                oled.pixel(x_pix, y_pix, 1)
            oled.show()
        
    while(enterButton.value() != 0):
        utime.sleep(0.01)
    oled.fill(0)

secondMode = False
secondButton = Pin(12, Pin.IN, Pin.PULL_UP)
secondLightIndicator = Pin(13, Pin.OUT)
buildString = ''
zeroOne = Pin(2, Pin.IN, Pin.PULL_UP)
twoThree = Pin(3, Pin.IN, Pin.PULL_UP)
fourFive = Pin(6, Pin.IN, Pin.PULL_UP)
sixSeven = Pin(4, Pin.IN, Pin.PULL_UP)
eightNine = Pin(5, Pin.IN, Pin.PULL_UP)
negativeDecimal = Pin(18, Pin.IN, Pin.PULL_UP)
plusMinus = Pin(9, Pin.IN, Pin.PULL_UP)
multiplyDivide = Pin(8, Pin.IN, Pin.PULL_UP)
openPcloseP = Pin(10, Pin.IN, Pin.PULL_UP)
enterButton = Pin(11, Pin.IN, Pin.PULL_UP)
deleteButton = Pin(19, Pin.IN, Pin.PULL_UP)
traverseButton = Pin(20, Pin.IN, Pin.PULL_UP)
exponentGraph = Pin(22, Pin.IN, Pin.PULL_UP)





# Initialize I2C
i2c = I2C(0, scl=Pin(1), sda=Pin(0), freq=400000)
oled = ssd1306.SSD1306_I2C(128, 64, i2c)

def draw_circle(oled, cx, cy, r):
    for angle in range(0, 360, 5):
        rad = math.radians(angle)
        x = int(cx + r * math.cos(rad))
        y = int(cy + r * math.sin(rad))
        oled.pixel(x, y, 1)


def draw_smiley_with_lower_arm(angle_deg):
    global i
    oled.fill(0)

    cx = 64
    cy = 24+i  # raised face to make room for body and waving
    r = 15

    # Head
    draw_circle(oled, cx, cy, r)

    # Eyes
    oled.fill_rect(cx - 5, cy - 4, 2, 2, 1)
    oled.fill_rect(cx + 3, cy - 4, 2, 2, 1)

    # Smile
    for angle in range(45, 135, 2):
        rad = math.radians(angle)
        x = int(cx + 7 * math.cos(rad))
        y = int(cy + 7 * math.sin(rad)) + 2
        oled.pixel(x, y, 1)

    # Body
    body_top = cy + r
    body_bottom = body_top + 12
    oled.line(cx, body_top, cx, body_bottom, 1)

    # Legs
    oled.line(cx, body_bottom, cx - 7, body_bottom + 10, 1)
    oled.line(cx, body_bottom, cx + 7, body_bottom + 10, 1)

    # Arms anchor point (lower, near middle of torso)
    arm_origin_x = cx
    arm_origin_y = body_top + 5

    # Left arm (static)
    left_x2 = arm_origin_x - 15
    left_y2 = arm_origin_y + 5
    oled.line(arm_origin_x, arm_origin_y, left_x2, left_y2, 1)

    # Draw 3x3 hand at left arm tip
    for dx in range(-1, 2):
        for dy in range(-1, 2):
            oled.pixel(left_x2 + dx, left_y2 + dy, 1)

    # Right arm (waving)
    arm_len = 15
    angle_rad = math.radians(angle_deg)
    x2 = int(arm_origin_x + arm_len * math.cos(angle_rad))
    y2 = int(arm_origin_y - arm_len * math.sin(angle_rad))
    oled.line(arm_origin_x, arm_origin_y, x2, y2, 1)
    # Draw a small "hand" at the end of the waving arm
# Draw a 3x3 hand at the end of the waving arm
    for dx in range(-1, 2):
        for dy in range(-1, 2):
            oled.pixel(x2 + dx, y2 + dy, 1)
    oled.show()

# Animation loop
angle = 30
direction = 1
i = 0
jumpDirection = 1
while True:
    if(i>5):
        jumpDirection = jumpDirection*-1
    if(i<-10):
        jumpDirection = jumpDirection*-1
    i = i+2*jumpDirection
    draw_smiley_with_lower_arm(angle)
    utime.sleep(0.04)

    # Swing arm between 45° and 90°
    angle += direction * 5
    if angle > 40 or angle < 0:
        direction *= -1
    if(enterButton.value()==0):
        break

oled.write_cmd(0xAE)

i2c = I2C(0, scl=Pin(1), sda=Pin(0), freq=400000)
oled = ssd1306.SSD1306_I2C(128, 64, i2c)
utime.sleep(0.3)
used = True

while True:
    if(buildString == '1+1' and used != False):
        used = False
        oled.fill(0)
        oled.text("Are we fr rn",0,0)
        oled.show()
        utime.sleep(5)
        oled.fill(0)
    oled.text(buildString,0,0)
    oled.show()
    if(secondButton.value() == 0):
        if(secondMode):
            secondMode = False
            utime.sleep(0.2)
        else:
            secondMode = True
            utime.sleep(0.2)
    utime.sleep(0.1)
    if(secondMode):
        secondLightIndicator.value(1)
    if(not secondMode):
        secondLightIndicator.value(0)
    if(zeroOne.value() == 0):
        if(secondMode):
            buildString = buildString + '0'
            utime.sleep(0.15)
        else:
            buildString = buildString + '1'
            utime.sleep(0.15)
    if(twoThree.value() == 0):
        if(secondMode):
            buildString = buildString + '2'
            utime.sleep(0.15)
        else:
            buildString = buildString + '3'
            utime.sleep(0.15)
    if(fourFive.value() == 0):
        if(secondMode):
            buildString = buildString + '4'
            utime.sleep(0.15)
        else:
            buildString = buildString + '5'
            utime.sleep(0.15)
    if(sixSeven.value() == 0):
        if(secondMode):
            buildString = buildString + '6'
            utime.sleep(0.15)
        else:
            buildString = buildString + '7'
            utime.sleep(0.15)
    if(eightNine.value() == 0):
        if(secondMode):
            buildString = buildString + '8'
            utime.sleep(0.15)
        else:
            buildString = buildString + '9'
            utime.sleep(0.15)
    if(negativeDecimal.value() == 0):
        if(secondMode):
            buildString = buildString + '_'
            utime.sleep(0.15)
        else:
            buildString = buildString + '.'
            utime.sleep(0.15)
    if(plusMinus.value() == 0):
        if(secondMode):
            buildString = buildString + '-'
            utime.sleep(0.15)
        else:
            buildString = buildString + '+'
            utime.sleep(0.15)
    if(multiplyDivide.value() == 0):
        if(secondMode):
            buildString = buildString + '/'
            utime.sleep(0.15)
        else:
            buildString = buildString + '*'
            utime.sleep(0.15)
    if(openPcloseP.value() == 0):
        if(secondMode):
            buildString = buildString + ')'
            utime.sleep(0.15)
        else:
            buildString = buildString + '('
            utime.sleep(0.15)
    if(exponentGraph.value() == 0):
        if(secondMode):
            buildString = buildString + '^'
            utime.sleep(0.15)
        else:
            graphMenu()
    if(deleteButton.value() == 0):
        buildString = buildString[0:len(buildString)-1]
        oled.fill(0)
    if(enterButton.value() == 0):
        if(len(buildString)>0):
            printThing = solve(Algebra(buildString))
            printThing = str(printThing)
            oled.fill(0)
            oled.text(printThing,0,0)
            oled.show()
            itemsList.append(printThing)
            itemsList.append(buildString)
            utime.sleep(0.7)
            buildString = ''
            
            while(enterButton.value()==1):
                utime.sleep(0.001)
            if(enterButton.value()==0):
                oled.fill(0)
    if(traverseButton.value() == 0):
        if(secondMode):
            traverseNum = traverseNum-1
            if(traverseNum < 0):
                traverseNum = len(itemsList)-1
            buildString = itemsList[traverseNum]
            oled.fill(0)
            oled.text(str(buildString),0,0)
            oled.show()
            utime.sleep(0.5)
        else:
            traverseNum = traverseNum+1
            if(traverseNum >= len(itemsList)):
                traverseNum = 0
            buildString = itemsList[traverseNum]
            oled.fill(0)
            oled.text(str(buildString),0,0)
            oled.show()
            utime.sleep(0.5)

