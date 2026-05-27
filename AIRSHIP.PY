import pygame
import time 
import random
import math

pygame.init()

ancho = 1280
alto = 720  
dificultad = 4 # 1: Fácil, 2: Normal, 3: Difícil, 4: Experto, 5: Maestro

fondo = pygame.image.load("./imagenes/fondofinal.png")
naveenemiga = pygame.image.load("./imagenes/naveenemigafinal2redim2.png")
navejugador = pygame.image.load("./imagenes/navealiadafinalredim2.png") 
asteroideimg = pygame.image.load("./imagenes/asteroidfinalredim2.png")
bala = pygame.image.load("./imagenes/MisilTerminadoredim2.png")
balaenemiga = pygame.image.load("./imagenes/MisilTerminadoenemredim.png")
llavemejoradora = pygame.image.load("./imagenes/llaveTerminadaredim.png")
pygame.display.set_caption("SPACE COMBAT")

recibirDañoPorAsteroide = pygame.mixer.Sound("./sonidos/UndertaleSoulDamaged.mp3")
disparojugador = pygame.mixer.Sound("./sonidos/disparonavealiada.mp3")
disparoenemigo = pygame.mixer.Sound("./sonidos/disparoenemigo.mp3")
aparecellave = pygame.mixer.Sound("./sonidos/ApareceLlave.mp3")
llaverecogida = pygame.mixer.Sound("./sonidos/recogerllave.mp3")
llaverobada = pygame.mixer.Sound("./sonidos/llaverobada.mp3")
puntuacionsonido = pygame.mixer.Sound("./sonidos/Score.mp3")
recibirdañoalien = pygame.mixer.Sound("./sonidos/recibirDaño.mp3")
 
cancionbase = pygame.mixer.Sound("./musica/Mixdown/aircombatsong.wav")
baterialvl2 = pygame.mixer.Sound("./musica/Mixdown/aircombatnivel2.wav")
baterialvl3 = pygame.mixer.Sound("./musica/Mixdown/aircombatnivel3.wav")
baterialvl4 = pygame.mixer.Sound("./musica/Mixdown/aircombatnivel4.mp3")
baterialvl5 = pygame.mixer.Sound("./musica/Mixdown/aircombatnivel5.mp3")
baterialvl6 = pygame.mixer.Sound("./musica/Mixdown/aircombatnivel6.mp3")
baterialvl7 = pygame.mixer.Sound("./musica/Mixdown/aircombatnivel7.mp3")
lowhp = pygame.mixer.Sound("./musica/Mixdown/aircombatlowhp.wav")

ventana = pygame.display.set_mode((ancho, alto))
tasa_refresco = pygame.time.Clock()

gameover = False
puntuacion = 0
fuente = pygame.font.SysFont('arial', 30)

class Jugador(object):
    def __init__(self):
        self.img = navejugador
        self.anchoimg = self.img.get_width()
        self.largoimg = self.img.get_height()
        self.Xpos = ancho/2
        self.Ypos = 620
        self.aceleracion = 0.2  # stat 1: fuerte  4xchances
        self.velocidad = 0
        self.velocidadMaxima = 5  # stat 2: normal 3xchances
        self.calidadFrenado = 1.015 # stat 3: débil 6xchances
        self.TiempoRecarga = 120 # stat 4: Muy fuerte 3xchances
        self.velproyectilesadicional = 0 # stat 5: normal 6xchances
        self.fuerzainerciaproyectilesadicional = 0 #stat 6: normal 5xchances
        self.vidaproyectilesadicional = 0 # stat7: Excepcional     1xchances
        self.vida = 100 
        self.vidaMaxima = 100 #stat8: Excepcional 1x chances
        self.regeneracion = 0.003 #stat9: Expepcional 1x chances
        self.armadura = 2.8
        
    def regenerarVida(self):
        self.vida = self.vida + self.regeneracion
        if self.vida > self.vidaMaxima:
            self.vida = self.vidaMaxima
        
    def dibujado(self, ventana):
        ventana.blit(self.img, [self.Xpos, self.Ypos])
        
    def moverIzquierda(self):
        self.velocidad = self.velocidad - self.aceleracion
        if (self.velocidad <= self.velocidadMaxima*-1):
            self.velocidad = self.velocidadMaxima*-1
        self.Xpos = self.Xpos + self.velocidad
        self.controlarLimites()
        
    def moverDerecha(self):
        self.velocidad = self.velocidad + self.aceleracion
        if (self.velocidad >= self.velocidadMaxima):
            self.velocidad = self.velocidadMaxima
        self.Xpos = self.Xpos + self.velocidad
        self.controlarLimites()
        
    def sinPulsarMovimiento(self):
        self.velocidad = self.velocidad / self.calidadFrenado
        if self.velocidad <= 0.1 and self.velocidad >= -0.1:
            self.velocidad = 0
        self.Xpos = self.Xpos + self.velocidad
        self.controlarLimites()
        
    def controlarLimites(self):
        if (self.Xpos <= 1):
            self.Xpos = 1
            self.velocidad = 0
     
        if (self.Xpos >= 1200):
            self.Xpos = 1200
            self.velocidad = 0
            
             
    def mejorarStats(self):
        control = False
        i = 0
        while control == False and i<32:
            statrandom = random.randint(1,32)
            
            if statrandom <=4:
                self.aceleracion = self.aceleracion + 0.2
                i = i + 1
                control = True
                if self.aceleracion > 1.6:
                    control = False
                    self.aceleracion = 1.6
                else:
                    print("Aceleración mejorada!")    
            elif statrandom <=7:
                self.velocidadMaxima = self.velocidadMaxima + 1
                i = i + 1
                control = True
                if self.velocidadMaxima > 12:
                    control = False
                    self.velocidadMaxima = 12
                else:
                    print("Velocidad Máxima mejorada!")     
            elif statrandom <=13:
                self.calidadFrenado = self.calidadFrenado + 0.015
                i = i + 1
                control = True
                if self.calidadFrenado > 1.12:
                    control = False
                    self.calidadFrenado = 1.12
                else:
                    print("Calidad de frenado mejorada!")     
            elif statrandom <=16:
                self.TiempoRecarga = self.TiempoRecarga - 15
                i = i + 1
                control = True
                if self.TiempoRecarga < 30:
                    control = False
                    self.TiempoRecarga = 30  
                else:
                    print("Recarga mejorada!") 
            elif statrandom <=22:
                self.velproyectilesadicional = self.velproyectilesadicional + 1.5
                i = i + 1
                control = True
                if self.velproyectilesadicional > 10.5:
                    control = False
                    self.velproyectilesadicional = 10.5
                else:
                    print("Velocidad del proyectil mejorado!")     
            elif statrandom <=27:
                self.fuerzainerciaproyectilesadicional = self.fuerzainerciaproyectilesadicional + 0.03
                i = i + 1
                control = True
                if self.fuerzainerciaproyectilesadicional > 0.21:
                    control = False
                    self.fuerzainerciaproyectilesadicional = 0.21
                else:
                    print("balas con inercia de movimiento mejorado!")     
            elif statrandom <=28:
                self.vidaproyectilesadicional = self.vidaproyectilesadicional + 1
                i = i + 1
                control = True
                if self.vidaproyectilesadicional > 5:
                    control = False
                    self.vidaproyectilesadicional = 5
                else:
                    print("Fuerza del proyectil, mejorado!") 
            elif statrandom <=29: 
                self.regeneracion = self.regeneracion + 0.003
                i = i + 1
                control = True
                if self.regeneracion > 0.024:
                    control = False
                    self.regeneracion = 0.024
                else:
                    print("Regeneración de vida, mejorada!")
            elif statrandom <=30:
                self.vidaMaxima = self.vidaMaxima + 10
                i = i + 1
                control = True
                if self.vidaMaxima > 200:
                    control = False
                    self.vidaMaxima = 200
                else:
                    print("Vida Máxima mejorada!")
            elif statrandom <=32:
                self.armadura = self.armadura + 0.4
                i = i + 1
                control = True
                if self.armadura > 2.8:
                    control = False
                    self.armadura = 2.8
                else:
                    print("Armadura mejorada!")
        if i == 32:
            if (self.vida < self.vidaMaxima):
                self.vida = self.vida + 10 + dificultad
                print("Salud restaurada!")
            else:
                print("Tu nave está en plena forma!")
                    
class Proyectil(object):
    def __init__(self, jugador):
        self.img = bala
        self.anchoimg = self.img.get_width()
        self.largoimg = self.img.get_height()
        self.Xpos = jugador.Xpos + 25
        self.Ypos = jugador.Ypos + 5
        self.VelProyectil = 3 + jugador.velproyectilesadicional
        self.fuerzainercia = 0 + jugador.fuerzainerciaproyectilesadicional
        self.vida = 1 + jugador.vidaproyectilesadicional
        self.inercia = jugador.velocidad*self.fuerzainercia
        
    def movimiento(self):
        self.Ypos = self.Ypos - self.VelProyectil
        self.Xpos = self.Xpos + self.inercia
    
    def dibujado(self, ventana):
        ventana.blit(self.img, [self.Xpos, self.Ypos])
    
    def fueradepantalla(self):
        if self.Xpos > 1280 or self.Xpos < 0 or self.Ypos < -40 or self.Ypos > 720:
            return True
        else:
            return False

class Asteroide(object):
    levelAst = 1
    def __init__(self):
        self.img = asteroideimg
        self.anchoimg = self.img.get_width()
        self.largoimg = self.img.get_height()
        self.Xpos = random.randint(0,1150)
        self.Ypos = -140
        self.vida = self.levelAst
        self.daño = self.levelAst/4
    def movimiento (self):
        if self.Ypos > 530:
            self.Ypos = self.Ypos + int((self.levelAst+1)/2)/1.1
        else:
            self.Ypos = self.Ypos + int((self.levelAst+1)/2)
            
    def dibujado(self, ventana):
        ventana.blit(self.img, [self.Xpos, self.Ypos])
    def fueradepantalla(self):
        if self.Xpos > 1280 or self.Xpos < 0 or self.Ypos > 720:
            return True
        else:
            return False

class Alien(object):
    levelAlien = 1
    def __init__(self):
        self.img = naveenemiga
        self.anchoimg = self.img.get_width()
        self.largoimg = self.img.get_height()
        self.Xpos = random.randint(0,1200)
        self.Ypos = -110
        self.vida = self.levelAlien/2  
        self.direccion = 0
        self.velocidad = self.levelAlien * 0.6
        self.daño = 10+(2*self.levelAlien)
        self.direccioninicial = True
        self.recarga = 110 - self.levelAlien * 8
    def movimiento (self, jugador):
        if (self.Ypos < 80):
            self.Ypos = self.Ypos + 1.5
        else:
            self.Ypos = self.Ypos + self.levelAlien*0.15
        if (self.Ypos > 350):
            self.Ypos = 350
        if (self.Xpos < jugador.Xpos - 100 and self.direccion == -1 ) or self.Xpos < -50:
            if self.Xpos < -50:
                self.direccion = 1
            else: 
                aleatorio = random.randint(1,40)
                if (aleatorio == 1):
                    self.direccion = 1
        elif (self.Xpos > jugador.Xpos + 100 and self.direccion == 1) or self.Xpos > 1210:
            if self.Xpos > 1210:
                self.direccion = -1
            else: 
                aleatorio = random.randint(1,40)
                if (aleatorio == 1):
                    self.direccion = -1
        elif (self.direccioninicial == True): 
            while (self.direccion == 0):
                self.direccion = random.randint(-1,1)
        self.Xpos = self.Xpos + (self.direccion * self.velocidad)
        self.direccioninicial = False
        
    def disparar(self, framesdispenemigo, jugador):
        if (framesdispenemigo >= self.recarga):
            if (self.Xpos <= jugador.Xpos + (20+2.5*self.levelAlien) and self.Xpos >= jugador.Xpos - (20+2.5*self.levelAlien)):
                return True
        else:
            return False
        
    def dibujado (self, ventana):
        ventana.blit(self.img, [self.Xpos, self.Ypos])             
         
class Proyectilenemigo(Proyectil):
    
    def __init__(self, alien):
        self.img = balaenemiga
        self.anchoimg = self.img.get_width()
        self.largoimg = self.img.get_height()
        self.Xpos = alien.Xpos + (alien.anchoimg/2) 
        self.Ypos = alien.Ypos + (2*alien.largoimg/3)
        self.VelProyectil = 2+0.5*alien.levelAlien
        self.fuerzainercia = 0.015*alien.levelAlien
        self.daño = alien.daño
        self.vida = 0.75+(alien.levelAlien*0.25)
        self.inercia = alien.velocidad*self.fuerzainercia
        
    def movimiento(self):
        self.Ypos = self.Ypos + self.VelProyectil
        self.Xpos = self.Xpos + self.inercia

class Llavemejora(object):
    velocidad = 2
    def __init__ (self, enemigo=None):
        self.img = llavemejoradora
        self.anchoimg = self.img.get_width()
        self.largoimg = self.img.get_height()
        self.tiempo = 0
        
        if enemigo is not None:
            self.Xpos = enemigo.Xpos + (enemigo.anchoimg/2)
            self.Ypos = enemigo.Ypos + (2*enemigo.largoimg/3)
            
        else:
            self.Xpos = random.randint(5,1170)
            self.Ypos = -90
        
    def movimiento(self):
        self.Ypos = self.Ypos + self.velocidad
    
    def dibujado(self, ventana):
        ventana.blit(self.img, [self.Xpos, self.Ypos])
        
    def fueradepantalla(self):
        if self.Xpos > 1280 or self.Xpos < 0 or self.Ypos < -90 or self.Ypos > 720:
            return True
        else:
            return False
    
        
        
def dibujarVentana():
    ventana.blit(fondo,(0,0))
    jugador.dibujado(ventana)

    textoVidas = fuente.render('Vida: '+str(round(jugador.vida,2)), 1, (255, 255, 255))
    textoPuntuacion = fuente.render('Puntuacion: '+str(round(puntuacion,5)), 1, (255, 255, 255))
    for proyectil in proyectiles: 
        proyectil.dibujado(ventana)
    for asteroide in asteroides:
        asteroide.dibujado(ventana)
    for alien in aliens:
        alien.dibujado(ventana)
    for proyectilenem in proyectilesenem:
        proyectilenem.dibujado(ventana)
    for llave in llaves:
        llave.dibujado(ventana)
    ventana.blit(textoVidas, (5, 5))
    ventana.blit(textoPuntuacion, (5, 45))
    pygame.display.update()
    
def calculoHitBox(proyectil, enemigo):
        if (proyectil.Xpos >= enemigo.Xpos and proyectil.Xpos <= enemigo.Xpos + enemigo.anchoimg) or proyectil.Xpos + proyectil.anchoimg >= enemigo.Xpos and proyectil.Xpos + proyectil.anchoimg <= enemigo.Xpos + enemigo.anchoimg:
            if (proyectil.Ypos >= enemigo.Ypos and proyectil.Ypos <= enemigo.Ypos + enemigo.largoimg) or proyectil.Ypos + proyectil.largoimg >= enemigo.Ypos and proyectil.Ypos + proyectil.largoimg <= enemigo.Ypos + enemigo.largoimg:
                return True
        else:  
            return False
        
def calculoDaño(daño, armadura):
    resultado = daño - armadura
    if resultado <= 0.2:
        return 0.2
    else:
        return resultado
    
romperbuclesbug = True
romperbuclesbugprenem = True
run = True
jugador = Jugador()
proyectiles = []
proyectilesenem = []
asteroides = []
aliens = []
llaves = []
framesRecarga = 0
framesdispenemigo = 0
mejoras = 0
cancionbase.play(-1)
cancionbase.set_volume(20)

baterialvl2.play(-1)
baterialvl3.play(-1)
"""
baterialvl4.play(-1)
baterialvl5.play(-1)
baterialvl6.play(-1)
baterialvl7.play(-1)
"""
lowhp.play(-1)

baterialvl2.set_volume(0)
baterialvl3.set_volume(0)
"""
baterialvl4.set_volume(0)
baterialvl5.set_volume(0)
baterialvl6.set_volume(0)
baterialvl7.set_volume(0)
"""
lowhp.set_volume(0)
bateriaponer = 3
nivelalfinal = 2
inmortal = False
while run:
    jugador.regenerarVida()
    if jugador.vida <= jugador.vidaMaxima*0.3:
        lowhp.set_volume(100)
    else:
        lowhp.set_volume(0)
    nivelTotal = Alien.levelAlien + Asteroide.levelAst
    if nivelalfinal != nivelTotal:
        bateriaponer = bateriaponer + 1
    if bateriaponer%3 == 0:
        baterialvl2.set_volume(0)
        baterialvl3.set_volume(0)
    elif bateriaponer%3 == 1:
        baterialvl2.set_volume(30)
        baterialvl3.set_volume(0)
    elif bateriaponer%3 == 2:
        baterialvl2.set_volume(0)
        baterialvl3.set_volume(30)    
    """
    if nivelTotal >=18:
        baterialvl7.set_volume(30)
        baterialvl6.set_volume(0)
    elif nivelTotal >= 15:
        baterialvl6.set_volume(30)
        baterialvl5.set_volume(0)
    elif nivelTotal >= 12:
        baterialvl5.set_volume(30)
        baterialvl4.set_volume(0)
    if nivelTotal >= 8:
        baterialvl4.set_volume(30)
        baterialvl3.set_volume(0)
    elif nivelTotal >= 5:
        baterialvl3.set_volume(30)
        baterialvl2.set_volume(0)
    elif nivelTotal >= 3:
        baterialvl2.set_volume(30)  
    """
       
    #Lo que pasa en cada frame con los proyectiles
    for proyectil in proyectiles:
        #movimiento
        proyectil.movimiento()
        #desaparecerlo si está fuera de pantalla
        if proyectil.fueradepantalla():
            proyectiles.pop(proyectiles.index(proyectil))
            
    #Lo que pasa en cada frame con los asteroides
    for asteroide in asteroides:
        if calculoHitBox(jugador, asteroide):
            jugador.vida = jugador.vida - calculoDaño(asteroide.daño, jugador.armadura/2)
            recibirDañoPorAsteroide.play()
    for asteroide in asteroides:
        #movimiento
        asteroide.movimiento()
        #desaparecerlo si está fuera de pantalla
        if asteroide.fueradepantalla():
            asteroides.pop(asteroides.index(asteroide))
        #Cálculo de hitbox con proyectil
        
        for proyectil in proyectiles:
            if calculoHitBox(proyectil, asteroide):
                asteroide.vida = asteroide.vida - 1
                if asteroide.vida <= 0:
                    SpamMejora = random.randint(1,3+int(Asteroide.levelAst/2))
                    if SpamMejora == 1:
                        llaves.append(Llavemejora(asteroide))
                        aparecellave.play()
                        mejoras = mejoras + 1
                    asteroides.pop(asteroides.index(asteroide))
                    puntuacionsonido.play()
                    puntuacion = puntuacion + Asteroide.levelAst*5
                proyectil.vida = proyectil.vida - 1
                if proyectil.vida <= 0:
                    proyectiles.pop(proyectiles.index(proyectil))

    framesdispenemigo = framesdispenemigo + 1
    #Lo que pasa en cada frame con los aliens
    for alien in aliens:
        alien.movimiento(jugador)
        if alien.disparar(framesdispenemigo, jugador): 
            framesdispenemigo = 0
            disparoenemigo.play()
            proyectilesenem.append(Proyectilenemigo(alien))
        for proyectil in proyectiles:
            if calculoHitBox(proyectil, alien):
                alien.vida = alien.vida - 1
                if alien.vida <= 0:
                    SpamMejora = random.randint(1,4+int(Alien.levelAlien/2))
                    if SpamMejora == 1:
                        llaves.append(Llavemejora(alien))
                        mejoras = mejoras + 1
                    aliens.pop(aliens.index(alien))
                    puntuacion = puntuacion + Alien.levelAlien*3
                    puntuacionsonido.play()
                proyectil.vida = proyectil.vida - 1
                if proyectil.vida <= 0:
                    proyectiles.pop(proyectiles.index(proyectil))
                    
    #lo que pasa con los disparos de los aliens
    for proyectilenem in proyectilesenem:
        proyectilenem.movimiento()
    
    for proyectilenem in proyectilesenem:
        if romperbuclesbugprenem == False:
            break
        for proyectil in proyectiles:
            # las hitboxs de los disparos de los aliens y colisiones
            if calculoHitBox(proyectilenem, proyectil):
                proyectil.vida = proyectil.vida - 1
                proyectilenem.vida = proyectilenem.vida - 1
                if (proyectil.vida <= 0):
                    proyectiles.pop(proyectiles.index(proyectil))
                if (proyectilenem.vida <= 0):
                    proyectilesenem.pop(proyectilesenem.index(proyectilenem))
                    puntuacion = puntuacion + Alien.levelAlien
                    puntuacionsonido.play()
                    romperbuclesbugprenem = False
                    break
                
    for proyectilenem in proyectilesenem:           
        if calculoHitBox(proyectilenem, jugador):
            jugador.vida = jugador.vida - calculoDaño(proyectilenem.daño, jugador.armadura*2)
            recibirdañoalien.play()
            proyectilesenem.pop(proyectilesenem.index(proyectilenem))
            
                
            
    romperbuclesbugprenem = True
    
    #lo que pasa con las llaves de mejora
    for llave in llaves:
        llave.movimiento()
        llave.tiempo = llave.tiempo + 1
        if llave.fueradepantalla():
            llaves.pop(llaves.index(llave))
        if calculoHitBox(llave, jugador):
            jugador.mejorarStats()
            llaverecogida.play()
            mejoras = mejoras + 1 
            llaves.pop(llaves.index(llave))
            romperbuclesbug = False
            if Llavemejora.velocidad <= 8:
                Llavemejora.velocidad = Llavemejora.velocidad + 0.125
                
    for llave in llaves:
        if romperbuclesbug == False:
            break
        for alien in aliens:
            if calculoHitBox(llave, alien):
                if alien.Ypos >= 300 and llave.tiempo >= 240/Llavemejora.velocidad:
                    if (Alien.levelAlien <= 9):
                        subealeatorio = random.randint(1,50)
                        if subealeatorio == 1:
                            Alien.levelAlien = Alien.levelAlien + 1
                            print("Alien sube de nivel a "+str(Alien.levelAlien))
                    llaves.pop(llaves.index(llave))
                    llaverobada.play()
                    romperbuclesbug = False
                    break
                    
    for llave in llaves:
        if romperbuclesbug == False:
            romperbuclesbug = True
            break
        for asteroide in asteroides:
            if calculoHitBox(llave, asteroide):
                if asteroide.Ypos >= 300 and llave.tiempo >= 240/Llavemejora.velocidad:
                    if (Asteroide.levelAst <= 9):
                        subealeatorio = random.randint(1,50)
                        if subealeatorio == 1:
                            Asteroide.levelAst = Asteroide.levelAst + 1  
                            print("Asteroide sube de nivel a "+str(Asteroide.levelAst))
                    llaves.pop(llaves.index(llave))
                    llaverobada.play()
                    romperbuclesbug = False
                    break  
    framesRecarga = framesRecarga + 1
    SpamAsteroide = random.randint(1,int((200-(Asteroide.levelAst*12))/(0.30*(dificultad-1)+1)))
    if SpamAsteroide == 1: 
        asteroides.append(Asteroide())
    if Alien.levelAlien <= 9:
        SpamAlien = random.randint(1,int((300-(Alien.levelAlien*25))/(0.05*(dificultad-1)+1))) 
    else: 
        SpamAlien = random.randint(1,int((300-(Alien.levelAlien*22.5))*(0.8-(0.015*dificultad)))) 
    if SpamAlien == 1:
        aliens.append(Alien()) 
    SpamMejora = random.randint(1,int((800-16*Alien.levelAlien-16*Asteroide.levelAst+32*mejoras)*(0.40*(dificultad-1)+1)))
    if SpamMejora == 1:
        llaves.append(Llavemejora())
        aparecellave.play()
    nivelalfinal = Alien.levelAlien + Asteroide.levelAst 
    subirDificultadAsteroides = random.randint(1,10000-dificultad*1000)
    if subirDificultadAsteroides == 1:
        if Asteroide.levelAst < 10:
            Asteroide.levelAst = Asteroide.levelAst + 1
            print("Nivel del Asteroide subido a "+str(Asteroide.levelAst))
        elif Alien.levelAlien < 10:
            Alien.levelAlien = Alien.levelAlien + 1
            print("Nivel del Alien subido a "+str(Alien.levelAlien))
    subirDificultadAliens = random.randint(1,12000-dificultad*1000)
    if subirDificultadAliens == 1:
        if Alien.levelAlien < 10:
            Alien.levelAlien = Alien.levelAlien + 1
            print("Nivel del Alien subido a "+str(Alien.levelAlien))
        elif Asteroide.levelAst < 10:
            Asteroide.levelAst = Asteroide.levelAst + 1
            print("Nivel del Asteroide subido a "+str(Asteroide.levelAst))
    tasa_refresco.tick(60)
    if not gameover:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and not keys[pygame.K_RIGHT]:
            jugador.moverIzquierda()
        elif keys[pygame.K_RIGHT] and not keys[pygame.K_LEFT]:
            jugador.moverDerecha()
        else:
            jugador.sinPulsarMovimiento()
        
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
            
        if event.type == pygame.KEYDOWN: 
            if (event.key == pygame.K_SPACE or event.key == pygame.K_UP) and framesRecarga > jugador.TiempoRecarga:
                proyectiles.append(Proyectil(jugador))
                disparojugador.play()
                framesRecarga = 0
            if (event.key == pygame.K_k):
                jugador.aceleracion = 1.6
                jugador.velocidadMaxima = 12
                jugador.TiempoRecarga = 30
                jugador.calidadFrenado = 1.12
                jugador.velproyectilesadicional = 10.5
                jugador.fuerzainerciaproyectilesadicional = 0.21
                jugador.vidaproyectilesadicional = 5
                jugador.regeneracion = 0.024
                jugador.vidaMaxima = 200
                jugador.vida = 200
                armadura = 2.8
                Asteroide.levelAst = 10
                Alien.levelAlien = 10
                mejoras = 75
                Llavemejora.velocidad = 8
                print("Llevando la experiencia de juego a los niveles máximos")
            if (event.key == pygame.K_p):
                if inmortal == False:
                    inmortal = True
                    print("Truco de inmortalidad activado!")
                else:
                    inmortal = False
                    print("Truco de inmortalidad desactivado!")
    if inmortal == True:
        if jugador.vida <=0:
            jugador.vida = 0.1
    dibujarVentana()
    if jugador.vida <= 0:
        run = False
pygame.quit()            