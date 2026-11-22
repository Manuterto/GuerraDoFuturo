import math
import pygame

pygame.init()
tela=pygame.display.set_mode((600, 400))
relogio=pygame.time.Clock()
mapa=[
    "###############",
    "#.....#.......#",
    "#.....#.......#",
    "#..#.....##...#",
    "#.............#",
    "#####.......#.#",
    "#......#......#",
    "##.........####",
    "#####........##",
    "###############"
]
ESCALA=8
x,y,angulo=1.5, 4.5, 0.0
CAMPO_VISAO=math.pi/3
COLUNAS=120
LARGURA=600//COLUNAS
inimigos=[[9.5, 4.5],[11.5, 1.5],[8.5,7.5]]#os inimigos são uma lista de posições no mapa/cada robo é uma lista com x e y
tiro=0#tiro eh um contador

def parede(px,py):
    if not (0<=int(py)<len(mapa) and 0<=int(px)<len(mapa[0])):#fora do mapa conta como parede
        return True
    return mapa[int(py)][int(px)]=="#"

def raio(a):
    c, s=math.cos(a),math.sin(a)
    d=0
    while not parede(x+c*d,y+s*d):
        d+=0.2
    return d#retornar a distancia até a parede

rodando=True #mantém o laço ativo enquantoa a tela estiver aberta
while rodando:
    for evento in pygame.event.get():
        if evento.type==pygame.QUIT:#fechar a janela
            rodando=False
        if evento.type==pygame.KEYDOWN:
            if evento.key==pygame.K_SPACE:#se a barra pressionada for a de espaço
                tiro=6
    teclas=pygame.key.get_pressed()
    giro=teclas[pygame.K_RIGHT]-teclas[pygame.K_LEFT]
    angulo+=giro*0.05
    frente=teclas[pygame.K_UP]-teclas[pygame.K_DOWN]
    passo=frente*0.08
    dx=math.cos(angulo)*passo
    dy=math.sin(angulo)*passo
    if not parede(x+dx*4, y): #antes de andar a camera n encosta na parede pq multiplicou por 4
        x+=dx
    if not parede(x,y+dy*4):
        y+=dy #o y avança quando não há parede

    tela.fill('gray10') 
    distancias=[]
    pygame.draw.rect(tela,'darkblue',(0,200,600,200))
    for i in range(COLUNAS):
        a=angulo-CAMPO_VISAO/2+CAMPO_VISAO*i/COLUNAS
        d=raio(a)
        px=x+math.cos(a)*d
        py=y+math.sin(a)*d
        d*=math.cos(a-angulo)
        distancias.append(d)#guardar a distancia do raio
        luz=max(30,230-d*22)
        if abs(px-round(px))<0.03:
            luz*=0.7
        altura=min(400,400/d)#truque da perspectiva 
        cor=(int(luz),int(luz*0.9), int(luz*0.75))
        faixa=(i*LARGURA,200-altura/2,LARGURA, altura)
        pygame.draw.rect(tela, cor, faixa)
        pygame.draw.line(tela, 'yellow',(x*ESCALA, y*ESCALA),
                        (px*ESCALA, py*ESCALA))
    inimigos.sort(key=lambda e: -math.dist(e, (x, y)))
    for inimigo in inimigos[:]:#os dois pontos entre colchetes criam uma cópia da lista
        dx,dy=inimigo[0]-x, inimigo[1]-y
        distancia=math.hypot(dx,dy)
        if distancia>0.8:
            inimigo[0]-=dx/distancia*0.03
            inimigo[1]-=dy/distancia*0.03
        rel=math.atan2(dy, dx)-angulo
        rel=(rel+math.pi)%(2*math.pi)-math.pi
        sx=300+rel/(CAMPO_VISAO/2)*300 
        col=int(sx/LARGURA)
        if not 0<=col<COLUNAS or distancias[col]<distancia:
            continue#o robo n pode ser visto, desenhe o proximo robo
        altura=400/distancia#os robos seguem a mesma regra q as paredes
        corpo=pygame.Rect(0,0,altura*0.5, altura*0.7)#o corpo eh um retangulo
        corpo.midbottom=(sx,200+altura/2)
        pygame.draw.ellipse(tela, 'grey',corpo)
        for ox in(sx-altura*0.1, sx+altura*0.1):#olhos
            olho=(ox, corpo.y+altura*0.2)
            pygame.draw.circle(tela, 'red', olho, altura/20)
        if tiro==6 and abs(sx-300)<altura*0.25:
            inimigos.remove(inimigo)
            tiro=5
    for my, linha in enumerate(mapa):
        for mx, c in enumerate(linha):#Percorre os caracteres
            if c=='#':#quando c é uma parede
                bloco=( mx*ESCALA, my*ESCALA, ESCALA, ESCALA)
                pygame.draw.rect(tela, 'gray40',bloco)
    for ex, ey in inimigos:
        pos=(ex*ESCALA, ey*ESCALA)
        pygame.draw.circle(tela, 'red',pos,3)
    pygame.draw.circle(tela, 'white', (x*ESCALA, y*ESCALA),5)


    if tiro>0:#se o tiro eh maior q zero, ent ele existe, logo criamos as cores do tiro
        pygame.draw.circle(tela, 'orange',(300, 270),34)
        pygame.draw.circle(tela, 'yellow', (300, 270), 18)
        tiro-=1
    arma=[(255, 400),(280, 320),(320, 320),(345, 400)]
    pygame.draw.polygon(tela, 'gray32', arma)
    pygame.draw.rect(tela, 'gray20', (288, 280, 24, 60))
    pygame.draw.circle(tela, 'white', (300, 200), 3)
    pygame.display.flip()
    relogio.tick(30)
    #cada raio mede a distancia até uma parede, os robos seguem a mesma conta.


pygame.quit()