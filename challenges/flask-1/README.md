docker build -t flask-1 .
docker run -d --name flask -p 80:6767 flask-1