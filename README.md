# GUERRA DO FUTURO

**Projeto Final – Introdução a Algoritmos/Programação**

Jogo desenvolvido em Python utilizando a biblioteca Pygame.

## Integrantes do grupo

- Manuela Terto
- Davi Alves
- Kennedy Pereira
- Luanna Rodrigues

## Descrição do jogo

*Simulation Breaker* é um jogo de ação e sobrevivência ambientado em um mundo pós-apocalíptico dominado pela inteligência artificial.

A humanidade foi derrotada pelas máquinas, e o mundo passou a ser controlado por uma inteligência artificial que mantém os últimos sobreviventes presos em simulações. O jogador assume o papel de um personagem que tenta escapar desse sistema, enfrentando agentes de inteligência artificial espalhados por diferentes labirintos.

Para conquistar sua liberdade, será necessário atravessar três labirintos, eliminar todos os agentes inimigos de cada fase e encontrar a porta de saída.

Ao concluir os três desafios, o jogador finalmente consegue escapar da simulação e descobre o verdadeiro mundo exterior: um cenário pós-apocalíptico devastado pela guerra entre humanos e máquinas.

## Objetivo do jogador

O objetivo principal é escapar da simulação criada pela inteligência artificial.

Para isso, o jogador deverá:

1. Explorar os três labirintos utilizando a câmera para visualizar e percorrer o cenário.
2. Encontrar e eliminar todos os agentes de inteligência artificial presentes em cada fase.
3. Liberar a porta de saída após derrotar todos os inimigos.
4. Atravessar a saída para avançar ao próximo labirinto.
5. Sobreviver até o último estágio e escapar definitivamente da simulação.

## Fases do jogo

O jogo possui três fases, organizadas em ordem crescente de dificuldade.

### Fase 1 – O Despertar

O jogador inicia sua jornada dentro do primeiro labirinto, descobrindo que está preso em uma simulação controlada por uma inteligência artificial.

- Menor quantidade de agentes inimigos.
- Labirinto com estrutura mais simples.
- Introdução à movimentação e ao sistema de combate.
- A porta de saída é liberada após eliminar todos os agentes.

### Fase 2 – Zona de Contenção

Após escapar do primeiro labirinto, o jogador chega a uma área de segurança controlada por agentes mais perigosos.

- Maior quantidade de inimigos.
- Labirinto mais complexo.
- Maior dificuldade para explorar o ambiente e eliminar os agentes.
- A saída continua bloqueada até que todos os inimigos sejam derrotados.

### Fase 3 – Núcleo da Inteligência Artificial

O último desafio acontece no centro de controle da inteligência artificial, onde o sistema concentra seus mecanismos de defesa.

- Maior dificuldade entre as três fases.
- Maior quantidade de agentes.
- Labirinto mais desafiador.
- Última oportunidade de derrotar os agentes e alcançar a saída.

Após eliminar todos os inimigos e atravessar a última porta, o jogador recebe uma mensagem informando que conseguiu escapar da simulação. Em seguida, é apresentado ao mundo exterior, um ambiente pós-apocalíptico devastado pelo domínio das máquinas.

## Regras do jogo

- O jogador deve explorar o labirinto e eliminar todos os agentes de inteligência artificial.
- Os agentes inimigos são representados por uma lista de coordenadas no código.
- O jogador utiliza o teclado para controlar a câmera e visualizar o cenário.
- Os disparos são realizados pressionando a tecla espaço.
- Os tiros devem atingir os agentes para eliminá-los.
- A porta de saída permanece bloqueada enquanto existir algum agente vivo na fase.
- Quando todos os agentes forem eliminados, a saída é liberada.
- Ao atravessar a porta, o jogador avança automaticamente para a próxima fase.
- Cada fase apresenta um nível de dificuldade superior ao anterior.
- O jogo termina quando o jogador atravessa a saída do terceiro labirinto e consegue escapar da simulação.

## Controles

| Tecla | Ação |
|---|---|
| Seta para cima (↑) | Movimentar a câmera para cima |
| Seta para baixo (↓) | Movimentar a câmera para baixo |
| Seta para esquerda (←) | Movimentar a câmera para a esquerda |
| Seta para direita (→) | Movimentar a câmera para a direita |
| Espaço | Atirar contra os agentes |
| ESC | Sair do jogo |

## Tecnologias utilizadas

- **Python:** linguagem de programação utilizada no desenvolvimento.
- **Pygame:** biblioteca responsável pela criação da interface gráfica, movimentação, câmera, colisões e mecânicas do jogo.

## Estrutura do projeto

O projeto está organizado da seguinte maneira:

- `main.py`: ponto de entrada da aplicação.
- `src/`: contém o código-fonte principal do jogo, incluindo o loop principal, regras, movimentação, combate, sprites e dados das fases.
- `assets/`: contém imagens, fontes e sons utilizados no jogo.
- `data/`: arquivos persistentes, como recordes e rankings, caso implementados.
- `tests/`: contém os testes unitários desenvolvidos com pytest.
- `docs/`: documentação do projeto, incluindo a proposta inicial.

## Como executar o projeto

### 1. Clonar o repositório

```bash
git clone LINK_DO_REPOSITORIO
```

### 2. Acessar a pasta do projeto

```bash
cd NOME_DA_PASTA
```

### 3. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 4. Executar o jogo

```bash
python main.py
```

## Como executar os testes

Para executar os testes automatizados utilizando pytest, utilize:

```bash
python -m pytest
```

## Considerações finais

*Simulation Breaker* foi desenvolvido como projeto final da disciplina de Introdução a Algoritmos/Programação, com o objetivo de aplicar os conhecimentos adquiridos durante o semestre na construção de um jogo utilizando Python e Pygame.

O projeto trabalha conceitos fundamentais de programação, como listas, coordenadas, estruturas condicionais, estruturas de repetição, funções, colisões e organização de código.

Além dos aspectos técnicos, o jogo apresenta uma narrativa de ficção científica que aborda a dominação da inteligência artificial e a luta pela liberdade em um mundo controlado por máquinas.

**Derrote os agentes. Atravesse os labirintos. Quebre a simulação.**
