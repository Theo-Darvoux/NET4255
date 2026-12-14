docker build -t flask-1 . 

docker tag flask-1 tdarvoux/flask-1:1.0

docker push tdarvoux/flask-1:1.0

docker tag tdarvoux/flask-1:1.0 tdarvoux/flask-1:latest

docker push tdarvoux/flask-1:latest



docker run -d --name flask -p 80:6767 flask-1