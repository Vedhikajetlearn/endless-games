import time, random, pyautogui,pgzrun
WIDTH, HEIGHT=pyautogui.size()
TITLE="Try to survive!"
pirates=[]
ninjastars=[]
coins=[]
ship=Actor("ship.png")
ship.pos=(WIDTH/2,HEIGHT-150)
score=0
lives=3
coinscollected=0
direction=1
gamestate="start"
bx,by=0,-185

def draw():
    screen.blit('ocean3.jpg',(bx,by))
    if gamestate=="start":
        screen.draw.text("Press space key to start.\n use ⬅️ and ➡️ arrow key to control\n collect coins and shoot ninjastars to defeat the pirates sing the sace key\n",center=(WIDTH/2,HEIGHT/2))
    elif gamestate=="play":    
        ship.draw()
        for i in pirates:
            i.draw()
        for i in ninjastars:
            i.draw()
        for i in coins:
            i.draw()
    screen.draw.text(f"score->{score}",(50,50))
    screen.draw.text(f"coinscollected->{coinscollected}",(WIDTH-250,50))
    screen.draw.text(f"lives->{lives}",center=(WIDTH/2,50))
    
def update():
    global score, lives, coinscollected, bx,by, direction, gamestate
    ship.angle+=direction
    if ship.angle>15 or ship.angle<-15:
        direction*=(-1)
    bx-=5
    if bx<-WIDTH:
        bx=0
    if keyboard.left:
        ship.x-=20
    elif keyboard.right:
        ship.x+=20
    if ship.x<0:
       ship.x=WIDTH
    elif ship.x>WIDTH:
        ship.x=0
    if keyboard.space:
        ninjastar=Actor("ninjastar.png")
        ninjastar.pos=ship.pos
        ninjastars.append(ninjastar)
    for i in ninjastars:
        i.y-=5
        if i.y<0:
            ninjastars.remove(i)
    for i in pirates:
        i.y+=5
        if i.y>HEIGHT:
            pirates.remove(i)
        if i.colliderect(ship):
            lives-=1
            if lives==0:
                gamestate="end"
            pirates.remove(i)
            continue
        for n in ninjastars:
            if n.colliderect(i):
                score+=1
                pirates.remove(i)
                ninjastars.remove(n)
                break
    for i in coins:
        i.y+=5
        if i.y>HEIGHT:
            coins.remove(i)
        if i.colliderect(ship):
            coinscollected+=1
            coins.remove(i)
            continue
def on_key_down(key):
    global gamestate
    if key==keys.SPACE and gamestate!="play":
        gamestate="play"
def createpirate():
    pirate=Actor("pirate.png")
    pirate.pos=(random.randint(50,WIDTH-50),0)
    pirates.append(pirate)
clock.schedule_interval(createpirate,1.75)

def createcoin():
    coin=Actor("coin.png")
    coin.pos=((random.randint(50,WIDTH-50),0))
    coins.append(coin)
clock.schedule_interval(createcoin,1.75)
pgzrun.go()