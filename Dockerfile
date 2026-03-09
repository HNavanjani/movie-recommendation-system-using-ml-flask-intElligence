# base image — slim python 3.10
FROM python:3.10-slim

# set working directory inside container
WORKDIR /app

# copy requirements first — docker caches this layer
# if requirements.txt has not changed, pip install is skipped on rebuild
COPY requirements.txt .

# install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# copy all project files into container
COPY . .

# expose port 5000 — flask default
EXPOSE 5000

# run the flask app
CMD ["python", "app.py"]