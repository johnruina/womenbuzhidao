######################################
# THE BEGINNING
# OF 
# HELL
######################################


#LIBARIES
import math
import random
import pygame
import time
import copy

pygame.init()

width = 1920
height = 1080

#WINDOW STUFF
midx = width//2
midy = height//2
gameWindow = pygame.display.set_mode((width, height))
running = True

#ENVIRONMENT VARIABLES
black = (0, 0, 0)
white = (255, 255, 255)
red = (255, 0, 0)
green = (0, 255, 0)
blue = (0, 0, 255)
yellow = (255, 255, 0)
orange = (255, 128, 0)
purple = (255, 0, 255)
brown = (128, 64, 0)
grey = (128, 128, 128)

ROOMX = 12
ROOMY = 12


##ASSETS AND OTHERS

wallimage = pygame.image.load('wall.png')
tileimage = pygame.image.load('tile.png')


#PROJECTILE FORMAT:
# 0 = sheet (sheet format goes [sprite,dmg])
# 1 = size maybe
# 2 = targetting player relateds or enemy relateds
# 3 = speed
# 4 = direction as a vector
# 5 = others like effects ig eg slow

PROJECTILESHEETS = {
    "Bullet" : []
}



#CHARACTER FORMAT:
# 0 = sheet
# 1 = health
# 2 = position
# 3 = additionals (dictionary)

CHARACTERSHEETS = {
    "Player" : []
    
    
}

#PYGAME VARIABLES
start = time.time()
clock = pygame.time.Clock()
fps = 60

#GAME RELATED VARIABLES
rooms = []
bridges = []
effects = []
characters = []


screenshake = 0

#INPUTS

MouseLeftButtonDown = False
MouseRightButtonDown = False
MouseX = 0
MouseY = 0

#FUNCTIONS

def GenerateCharacter(sheet):
    characters.append(copy.deepcopy(CHARACTERSHEETS[sheet]))

def GenerateBridges():

    bridges = []

    for i in range(len(rooms)):
        for iv in range(len(rooms)):

            if i != iv:

                if rooms[i][0][0] == rooms[iv][0][0]:
                    if rooms[i][0][1] == rooms[iv][0][1]+1 or rooms[i][0][1] == rooms[iv][0][1]-1:
                        if not ([i,iv] in bridges or [iv,i] in bridges):
                            bridges.append([i,iv])
                elif rooms[i][0][1] == rooms[iv][0][1]:
                    if rooms[i][0][0] == rooms[iv][0][0]+1 or rooms[i][0][0] == rooms[iv][0][0]-1:
                        if not [i,iv] in bridges and not [iv,i] in bridges:
                            bridges.append([i,iv])

def GenerateRoom(posx,posy):

    #ROOM TEMPLATE
    # 0 = location, 2 part array
    # 1 = type ig
    # 2 = mapdata, in an array

    room = []

    roomdata = []

    #ROOM OBJECTS DATA
    for i in range(ROOMY):
        roomdata.append([0] * ROOMX)


    room.append([posx,posy])
    room.append(0) #PLACEHOLDER
    room.append(roomdata)
    rooms.append(room)

    GenerateBridges()

def IsBoxInBox(x1,y1,sx1,sy1,x2,y2,sx2,sy2):
    if (x2-sx2/2<x1+sx1/2 and x2+sx2/2>x1-sx1/2) and (y2-sy2/2<y1+sy1/2 and y2+sy2/2>y1-sy1/2):
        return True
    else:
        return False

def GetImageX(image):
    return image.get_size()[0]
def GetImageY(image):
    return image.get_size()[1]
## PRE STARTING STUFF

GenerateRoom(0,0)
GenerateRoom(1,0)
GenerateRoom(2,0)
GenerateRoom(1,1)
GenerateCharacter("Player")

#LOADING STUFF

testvx = 0
testvy= 0

while running:
    ## INPUT
    keys = pygame.key.get_pressed()
    events = pygame.event.get()
    
    for event in events:
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                MouseLeftButtonDown = True
            elif event.button == 3:
                MouseRightButtonDown = True
        elif event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1:
                MouseLeftButtonDown = False
            elif event.button == 3:
                MouseRightButtonDown = False
        elif event.type == pygame.MOUSEMOTION:
            nmx,nmy = event.pos
            MouseX = nmx
            MouseY = nmy

    pygame.event.clear()

    ## OMNIESCENT INPUTS
    if MouseLeftButtonDown:
        screenshake += 50

    if keys[pygame.K_w]:
        testvy -= 5
    if keys[pygame.K_s]:
        testvy += 5
    if keys[pygame.K_a]:
        testvx -= 5
    if keys[pygame.K_d]:
        testvx += 5

    if keys[pygame.K_z]:
        print("z pressed")
    ## PLAYERLOGIC
    print(bridges)

    ##ENEMY LOGIC

    ##PROJECTILE LOGIC
    
    ### RENDER
    gameWindow.fill((8, 2, 2))


    #CAMERA LOGIC
    screenshakeangle = random.randint(0,359)
    screenshakevector = [screenshake*math.cos(math.radians(screenshakeangle)),screenshake*math.sin(math.radians(screenshakeangle))]
    camerax = testvx  + screenshakevector[0]
    cameray = testvy + screenshakevector[1]
    screenshake = max(min(screenshake - 1, screenshake //1.5),0)

    ##RENDER ROOMS
    
    #RENDER FLOOR TILES
   
    for iv in range(len(rooms)):

        for i in range(ROOMX):
            for ie in range(ROOMY):
                tilex = GetImageX(tileimage)
                tiley = GetImageY(tileimage)
                rect = tileimage.get_rect()
                rect.center = (100 + tilex * i - camerax + rooms[iv][0][0] *  tilex * ROOMX * 2, 100 + tiley * ie - cameray + rooms[iv][0][1] *  tiley * ROOMY * 2)
                
                gameWindow.blit(tileimage, rect)

    #RENDER WALLS

    #RENDER STUFF IN THE ROOM

    ##RENDER EFFECTS
    
    ##RENDER ENEMIES

    ##RENDER PLAYER

    ##pygame.draw.rect(gameWindow,green,(midx- tileSize/4,midy- tileSize/4,tileSize/2,tileSize/2))

    ##RENDER PROJECTILES
    

    ## WAIT
    pygame.display.update()
    clock.tick(60)

pygame.quit()

