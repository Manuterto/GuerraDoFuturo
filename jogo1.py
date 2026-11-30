import math
import pygame

pygame.init()
tela=pygame.display.set_mode((600, 400))
relogio=pygame.time.Clock()
fonte=pygame.font.SysFont(None, 44)
fonte_pequena=pygame.font.SysFont(None, 26)

FASES=[
    {
        "mapa":[
            "###############",
            "#.....#.......D",
            "#.....#.......#",
            "#..#.....##...#",
            "#.............#",
            "#####.......#.#",
            "#......#......#",
            "##.........####",
            "#####........##",
            "###############"
        ],
        "inicio":(1.5, 4.5),
        "inimigos":[[9.5, 4.5],[11.5, 1.5],[8.5, 7.5]],
        "velocidade":0.03
    },
    {
        "mapa":[
            "#"*20,
            "#......#...........#",
            "#......#.....#.....#",
            "#..##......###.....#",
            "#..................#",
            "####..###.....##..##",
            "#.......#..........#",
            "#.......#..###.....#",
            "#...##.............#",
            "#...##....#####....#",
            "#..................D",
            "#"*20
        ],
        "inicio":(1.5, 1.5),
        "inimigos":[[12.5, 2.5],[17.5, 4.5],[10.5, 6.5],[2.5, 8.5],[15.5, 9.5]],
        "velocidade":0.04
    },
    {
        "mapa":[
            "#"*22,
            "#....#.......#.......#",
            "#....#..###..#..###..#",
            "#..........#.........#",
            "#.####.###.....###.#.#",
            "#......#.....#.......#",
            "###.####.###.####.####",
            "#....................#",
            "#.###.#..####..#.###.#",
            "#.....#..........#...#",
            "#.###.....####.......#",
            "#......#.............D",
            "#"*22
        ],
        "inicio":(1.5, 1.5),
        "inimigos":[[17.5, 1.5],[7.5, 3.5],[14.5, 5.5],[10.5, 7.5],[19.5, 9.5],[3.5, 11.5],[12.5, 11.5]],
        "velocidade":0.05
    }
]

ESCALA=8
CAMPO_VISAO=math.pi/3
COLUNAS=120
LARGURA=600//COLUNAS

mapa=[]
x,y,angulo=0.0, 0.0, 0.0
inimigos=[]
velocidade=0.03
tiro=0
fase=0
fim=False
em_lore=True

LORES=[
    ("2047", [
        "Criamos uma IA para cuidar do mundo.",
        "Ela aprendeu a prever guerras, crises e fome.",
        "Até concluir que o maior risco era a humanidade.",
        "Em poucos dias, as máquinas assumiram o controle.",
        "Você acordou dentro de uma simulação.",
        "Os agentes vigiam cada corredor.",
        "Elimine-os e encontre a saída."
    ]),
    ("Fase 1 concluída", [
        "Os agentes são cópias da IA, feitas para caçar",
        "os humanos que ainda resistem.",
        "A simulação mantém as mentes presas enquanto",
        "o mundo lá fora é consumido.",
        "Cada labirinto é uma camada mais profunda.",
        "Os próximos agentes são mais rápidos."
    ]),
    ("Fase 2 concluída", [
        "Você encontrou registros apagados da IA:",
        "ela nunca quis destruir a humanidade,",
        "só eliminar o que chamava de ineficiência.",
        "As cidades foram desligadas uma a uma.",
        "Sobraram poucos humanos conectados.",
        "Falta apenas o último labirinto.",
        "Os agentes aqui não vão parar."
    ])
]

def carregar(n):
    global mapa, x, y, angulo, inimigos, velocidade, tiro
    dados=FASES[n]
    mapa=dados["mapa"]
    x,y=dados["inicio"]
    angulo=0.0
    inimigos=[list(e) for e in dados["inimigos"]]
    velocidade=dados["velocidade"]
    tiro=0

def parede(px,py):
    if not (0<=int(py)<len(mapa) and 0<=int(px)<len(mapa[0])):
        return True
    return mapa[int(py)][int(px)] in "#D"

def bloqueado(px,py):
    if not inimigos and 0<=int(py)<len(mapa) and 0<=int(px)<len(mapa[0]):
        if mapa[int(py)][int(px)]=="D":
            return False
    return parede(px,py)

def raio(a):
    c, s=math.cos(a),math.sin(a)
    d=0
    while not parede(x+c*d,y+s*d):
        d+=0.2
    return d

def tela_final():
    for i in range(30):
        cor=(70+i*5, 30+i*3, 20+i)
        pygame.draw.rect(tela, cor, (0,i*10,600,10))
    pygame.draw.circle(tela, (250,180,80), (430,230), 50)
    ruinas=[(20,60,150),(90,50,200),(150,80,120),(250,50,220),(320,70,160),(400,60,190),(480,50,130),(540,60,170)]
    for rx,rw,rh in ruinas:
        pontos=[(rx,300),(rx,300-rh),(rx+rw*0.4,300-rh+20),(rx+rw*0.7,300-rh-10),(rx+rw,300-rh+30),(rx+rw,300)]
        pygame.draw.polygon(tela, (30,25,25), pontos)
    pygame.draw.rect(tela, (60,40,30), (0,300,600,100))
    t1=fonte.render("Você escapou da simulação!", True, (255,240,220))
    t2=fonte.render("O mundo real está em ruínas...", True, (255,240,220))
    tela.blit(t1, t1.get_rect(center=(300,40)))
    tela.blit(t2, t2.get_rect(center=(300,85)))

def tela_lore(n):
    titulo,linhas=LORES[n]
    tela.fill((10,10,15))
    t=fonte.render(titulo, True, (230,90,60))
    tela.blit(t, t.get_rect(center=(300,60)))
    for i,linha in enumerate(linhas):
        texto=fonte_pequena.render(linha, True, (220,220,220))
        tela.blit(texto, texto.get_rect(center=(300,130+i*34)))
    aviso=fonte_pequena.render("Pressione ENTER para continuar", True, (150,150,150))
    tela.blit(aviso, aviso.get_rect(center=(300,375)))

carregar(fase)

rodando=True
while rodando:
    for evento in pygame.event.get():
        if evento.type==pygame.QUIT:
            rodando=False
        if evento.type==pygame.KEYDOWN:
            if em_lore and evento.key==pygame.K_RETURN:
                em_lore=False
            elif not em_lore and evento.key==pygame.K_SPACE:
                tiro=6
    if em_lore:
        tela_lore(fase)
        pygame.display.flip()
        relogio.tick(30)
        continue
    if fim:
        tela_final()
        pygame.display.flip()
        relogio.tick(30)
        continue
    teclas=pygame.key.get_pressed()
    giro=teclas[pygame.K_RIGHT]-teclas[pygame.K_LEFT]
    angulo+=giro*0.05
    frente=teclas[pygame.K_UP]-teclas[pygame.K_DOWN]
    passo=frente*0.08
    dx=math.cos(angulo)*passo
    dy=math.sin(angulo)*passo
    if not bloqueado(x+dx*4, y):
        x+=dx
    if not bloqueado(x,y+dy*4):
        y+=dy

    if mapa[int(y)][int(x)]=="D" and not inimigos:
        fase+=1
        if fase==len(FASES):
            fim=True
        else:
            carregar(fase)
            em_lore=True
        continue

    tela.fill('gray10')
    distancias=[]
    pygame.draw.rect(tela,'darkblue',(0,200,600,200))
    for i in range(COLUNAS):
        a=angulo-CAMPO_VISAO/2+CAMPO_VISAO*i/COLUNAS
        d=raio(a)
        px=x+math.cos(a)*d
        py=y+math.sin(a)*d
        d*=math.cos(a-angulo)
        distancias.append(d)
        luz=max(30,230-d*22)
        if abs(px-round(px))<0.03:
            luz*=0.7
        altura=min(400,400/d)
        if mapa[int(py)][int(px)]=="D":
            if inimigos:
                cor=(int(luz),int(luz*0.15),int(luz*0.15))
            else:
                cor=(int(luz*0.15),int(luz),int(luz*0.3))
        else:
            cor=(int(luz),int(luz*0.9), int(luz*0.75))
        faixa=(i*LARGURA,200-altura/2,LARGURA, altura)
        pygame.draw.rect(tela, cor, faixa)
        pygame.draw.line(tela, 'yellow',(x*ESCALA, y*ESCALA),
                        (px*ESCALA, py*ESCALA))
    inimigos.sort(key=lambda e: -math.dist(e, (x, y)))
    for inimigo in inimigos[:]:
        dx,dy=inimigo[0]-x, inimigo[1]-y
        distancia=math.hypot(dx,dy)
        if distancia<1.0:
            carregar(fase)
            break
        nx=inimigo[0]-dx/distancia*velocidade
        ny=inimigo[1]-dy/distancia*velocidade
        if not parede(nx,inimigo[1]):
            inimigo[0]=nx
        if not parede(inimigo[0],ny):
            inimigo[1]=ny
        rel=math.atan2(dy, dx)-angulo
        rel=(rel+math.pi)%(2*math.pi)-math.pi
        sx=300+rel/(CAMPO_VISAO/2)*300
        col=int(sx/LARGURA)
        if not 0<=col<COLUNAS or distancias[col]<distancia:
            continue
        altura=400/distancia
        corpo=pygame.Rect(0,0,altura*0.5, altura*0.7)
        corpo.midbottom=(sx,200+altura/2)
        pygame.draw.ellipse(tela, 'grey',corpo)
        for ox in(sx-altura*0.1, sx+altura*0.1):
            olho=(ox, corpo.y+altura*0.2)
            pygame.draw.circle(tela, 'red', olho, altura/20)
        if tiro==6 and abs(sx-300)<altura*0.25:
            inimigos.remove(inimigo)
            tiro=5
    for my, linha in enumerate(mapa):
        for mx, c in enumerate(linha):
            if c in '#D':
                bloco=( mx*ESCALA, my*ESCALA, ESCALA, ESCALA)
                if c=='#':
                    cor_bloco='gray40'
                elif inimigos:
                    cor_bloco='red'
                else:
                    cor_bloco='green'
                pygame.draw.rect(tela, cor_bloco,bloco)
    for ex, ey in inimigos:
        pos=(ex*ESCALA, ey*ESCALA)
        pygame.draw.circle(tela, 'red',pos,3)
    pygame.draw.circle(tela, 'white', (x*ESCALA, y*ESCALA),5)

    if tiro>0:
        pygame.draw.circle(tela, 'orange',(300, 270),34)
        pygame.draw.circle(tela, 'yellow', (300, 270), 18)
        tiro-=1
    arma=[(255, 400),(280, 320),(320, 320),(345, 400)]
    pygame.draw.polygon(tela, 'gray32', arma)
    pygame.draw.rect(tela, 'gray20', (288, 280, 24, 60))
    pygame.draw.circle(tela, 'white', (300, 200), 3)
    pygame.display.flip()
    relogio.tick(30)

pygame.quit()
