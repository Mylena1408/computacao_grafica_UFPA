# Trabalho Prático - Computação Gráfica

Aluno: Mylena dos Reis Sobral

Disciplina: Computação Gráfica

UFPA - Sistemas de Informação

Professor:
- Dr. Bianchi Serique Meiguins
- Dr. Carlos Gustavo Resque

Semestre 2026.2
# computacao_grafica_UFPA
Destinado a estudo de elementos da computacao gráfica

# Projeto de Computação Gráfica

Aplicação desenvolvida para a disciplina de Computação Gráfica da Universidade Federal do Pará (UFPA).

O software implementa diversos algoritmos clássicos de Computação Gráfica utilizando Python e PySide6, permitindo desenhar primitivas gráficas e visualizar projeções tridimensionais de um cubo.

---

## Funcionalidades

O sistema possui as seguintes implementações:

- Algoritmo DDA
- Algoritmo de Bresenham
- Circunferência de Bresenham
- Elipse
- Curva de Bézier
- Polilinha
- Projeção Ortogonal
- Projeção Oblíqua
- Projeção em Perspectiva
- Plano Cartesiano Interativo

---

## Tecnologias utilizadas

- Python 3.11+
- PySide6
- Qt Designer
- Programação Orientada a Objetos

---

# Estrutura do Projeto

```
Projeto/
│
├── algoritmos/
│   ├── bresenham.py
│   ├── dda.py
│   ├── bezier.py
│   ├── circunferencia.py
│   ├── elipse.py
│   ├── projecoes.py
│   └── ...
│
├── interface/
│   ├── canvas.py
│   ├── janela_principal.py
│   └── ...
│
├── modelos/
│   ├── cubo.py
│   └── ...
│
├── main.py
└── README.md
```

---

Requisitos

Antes de executar o projeto é necessário possuir:

- Python 3.11 ou superior
- pip

---

 Instalação

 1. Clone o repositório

```bash
git clone https://github.com/SEU-USUARIO/NOME-DO-REPOSITORIO.git
```

Entre na pasta:

```bash
cd NOME-DO-REPOSITORIO
```

---

## 2. Criar ambiente virtual (opcional, porém recomendado)

Windows

```bash
python -m venv venv
```

Ativar:

```bash
venv\Scripts\activate
```

Linux/Mac

```bash
python3 -m venv venv
```

Ativar

```bash
source venv/bin/activate
```

---

## 3. Instalar as dependências

```bash
pip install PySide6
```

Caso exista um arquivo `requirements.txt`, utilize:

```bash
pip install -r requirements.txt
```

---

# Executando o programa

Na raiz do projeto execute:

```bash
python main.py
```

A interface gráfica será aberta automaticamente.

---

# Como utilizar

1. Escolha um algoritmo na lista disponível.
2. Clique sobre o plano cartesiano para definir os pontos necessários.
3. O algoritmo será executado automaticamente.
4. Utilize o botão **Apagar** para limpar o canvas.
5. Para as projeções, selecione uma das opções disponíveis:

- Projeção Ortogonal
- Projeção Oblíqua
- Projeção em Perspectiva

O cubo será desenhado automaticamente após a seleção.

---

# Algoritmos Implementados

## DDA

Calcula pontos de uma reta utilizando incrementos em ponto flutuante.

---

## Bresenham

Calcula retas utilizando apenas operações inteiras, tornando-o mais eficiente.

---

## Circunferência

Implementação do algoritmo do ponto médio para desenhar circunferências.

---

## Elipse

Desenha elipses utilizando o algoritmo do ponto médio dividido em duas regiões.

---

## Curva de Bézier

Implementada utilizando a fórmula de Bernstein para geração de curvas suaves.

---

## Polilinha

Permite a construção de segmentos consecutivos ligados entre si.

---

## Projeção Ortogonal

Realiza a projeção eliminando a profundidade (eixo Z), preservando apenas X e Y.

---

## Projeção Oblíqua

Representa a profundidade através de deslocamentos inclinados, mantendo uma visão tridimensional simples.

---

## Projeção em Perspectiva

Simula a percepção humana, fazendo com que objetos mais distantes aparentem menor tamanho.

---

# Objetivo Acadêmico

Este projeto foi desenvolvido como atividade avaliativa da disciplina de Computação Gráfica, visando a implementação prática dos principais algoritmos fundamentais da área.

---

# Autor

**Mylena Reis Sobral**

Universidade Federal do Pará (UFPA)

Curso: Sistemas de Informação

Disciplina: Computação Gráfica

Professor: *BIANCHI SERIQUE MEIGUINS*

---

# Licença

Projeto desenvolvido exclusivamente para fins acadêmicos.
