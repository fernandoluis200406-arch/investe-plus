# Imagem base com Python
FROM python:3.14-slim

# Diretório de trabalho dentro do container
WORKDIR /app

# Copiar as dependências
COPY requirements.txt .

# Instalar as dependências
RUN pip install --no-cache-dir -r requirements.txt

# Copiar os arquivos do projeto
COPY . .

# Informar a porta utilizada pela aplicação
EXPOSE 5000

# Iniciar o Flask
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:app"]
