from microAlgebraClass import Algebra
from microExtraCalcFunctions import findCurP, parenthesisBreakdown
from machine import Pin, I2C
import ssd1306
import math
import time
from mainHolder import solve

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
    time.sleep(0.04)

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

while True:
    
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
    if(deleteButton.value() == 0):
        buildString = buildString[0:len(buildString)-1]
        oled.fill(0)
    if(enterButton.value() == 0):
        utime.sleep(0.5)
        printThing = solve(Algebra(buildString))
        printThing = str(printThing)
        oled.fill(0)
        oled.text(printThing,0,0)
        oled.show()
        while(enterButton.value()==1):
            utime.sleep(0.001)
        if(enterButton.value()==0):
            oled.fill(0)
        
    
    print(buildString)
    print(secondMode)  