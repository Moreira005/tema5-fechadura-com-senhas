# Trabalho Prático de Linguagens Formais e Autômatos (2026.2)

## Tema 5: Fechadura com Senha (AFD)

### Integrantes do Grupo

- Arthur Gomes de Albuquerque
- Gabriel Arthur Andrade da Silva
- Gustavo Moreira de Queiroz
- Joelson dos Santos Mendonça Junior
- Saulo Contreras de Assis

---

### Sobre o Projeto

Implementação em Python de um Autômato Finito Determinístico (AFD) para reconhecer sequências de dígitos que terminam com a senha `1213`.

---

### Como Compilar e Rodar

Certifique-se de ter o **Python 3** (ou versão superior recomendada) instalado em sua máquina.

#### 1. Executar a bateria automatizada de testes

O script lê o arquivo de testes, executa todas as palavras (obrigatórias e de borda) e exibe o veredito comparando o resultado esperado com o obtido:

**WINDOWS:**

```bash
python testes/script_teste.py
```

**LINUX:**

```bash
python3 testes/script_teste.py
```

#### 2. Executar o autômato manualmente (Modo Interativo)

2. Executar o autômato manualmente (Modo Interativo)

Este comando inicia o programa interativo para você digitar sequências e visualizar o passo a passo detalhado de quantos dígitos casaram a cada símbolo:

**WINDOWS:**

```bash
python src/automato.py
```

**LINUX:**

```bash
python3 src/automato.py
```

### Estrutura do Projeto

- **`docs/`**
  - `diagrama-automato.png`: Representação visual do AFD (desenhado no draw.io), mostrando todos os estados, transições e agrupamentos lógicos de símbolos.
  - `relatorio-automato.pdf`: Relatório completo (6 páginas) contendo a modelagem, definição formal do AFD, testes e limitações/decisões de implementação.
- **`src/`**
  - `automato.py`: Código-fonte principal que contém a lógica da máquina de estados. Lê os caracteres um a um, processa as transições da tabela e decide a aceitação da palavra, sem utilizar bibliotecas de expressões regulares.
- **`testes/`**
  - `palavras.txt`: Arquivo contendo as 28 palavras de teste (as obrigatórias do Tema 5 e as de borda elaboradas pelo nosso grupo), acompanhadas de seus respectivos vereditos esperados.
  - `script_teste.py`: Script de automação que processa o arquivo `palavras.txt` em lote, executando cada palavra no autômato e validando se o resultado obtido corresponde ao esperado.
- **`.gitignore`**: Arquivo de configuração do Git para ignorar arquivos temporários ou desnecessários no controle de versão.
- **`README.md`**: Este arquivo com as instruções de execução e informações sobre o projeto.
