<h1 align="center">Tema 1 - BIRCH</h1> 

## 1. Integrantes:
Eduardo Rosa Afonso (12311BSI275) · 
Eduardo Antonio Silva (12311BSI317) · 
Rogerio Anastacio (12311BSI279)

## 2. Código do Grupo:
Equipe 5 - Grupo Tema 1

## 3. Impressões digitais dos streams:
Sintética (bruta)      | sha256=40289be5e437e92714cac9c5c6a37688b3d4d14d83cc9931dcac05d5aa2bcad0 \
Sintética (Welford)    | sha256=9c3fa7714f590bf773e7e1b3f5b18f8a64b67dd5d7eb4e7e42369f2f62b8fe99 \
Elec2 (bruta)          | sha256=c665d8b6b599f5e4b5de0f9b2e5f0da0621fa6313887b8a4ccc673043302e394 \
Elec2 (Welford)        | sha256=6269dd431701ca55c016cd32edce61ecd9c1b65f6bbc47c1bd929e2b3f5d3b56 

## 4. Link do Vídeo:
Link Vídeo: https://youtu.be/8xYugzeq62c

## 5. Roteiro: Como Reproduzir os Resultados

### 5.1. Pré-requisitos
- Python 3.10 ou superior
- Git (opcional, para clonar o repositório)

### 5.2. Obter os Arquivos do Projeto
#### 5.2a. Clonando o Repositório Git:
  ```bash
  git clone https://github.com/master-rogerio/BIRCH.git
  cd BIRCH
  ```

#### 5.2b. Fazendo download manualmente (Sem usar Git):
1. Acesse o resositório no GitHub: `https://github.com/master-rogerio/BIRCH`
2. Clique no botão verde <kbd>&lt;&gt; Code</kbd> e selecione **Download ZIP**.
4. Extraia o arquivo `.ZIP` baixado em uma pasta de sua preferência (normalmente gerará a pasta `BIRCH-main`).
5. Abra o terminal e acesse a pasta criada:
  ```bash
  cd caminho/para/BIRCH-main
  ```

### 5.3. Instalação das Dependências
- Recomenda-se o uso de um ambiente virtual (venv), mas é possível instalá-las diretamente com:
```bash
pip install -r requirements.txt
pip install jupyterlab
```

### 5.4. Execução do pipeline completo
- Certifique-se de que o arquivo `facom_stream.py` e o notebook `TrabalhoFinal_BIRCH.ipynb` estejam na mesma pasta raiz e inicie o Jupyter
```bash
jupyter lab
```
 * No navegador abra o arquivo `TrabalhoFinal_BIRCH.ipynb`;
 * No menu superior, clique em Kernel -> Restart Kernel and Run All Cells

### 5.5. Saídas Esperadas
- Ao final da execução (com semente fixa `RANDON_STATE = 42`), o notebook gerará:
  * 3 arquivos CSV na pasta raiz com as métricas consolidadas dos experimentos.
  * 4 figuras (`.png`) na pasta `figuras` correspondentes aos gráficos gerados.
