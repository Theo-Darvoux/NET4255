docker build -t flask-2 ./flask

docker tag flask-2 tdarvoux/flask-2:2.0

docker tag tdarvoux/flask-2:2.0 tdarvoux/flask-2:latest

docker push tdarvoux/flask-2:2.0
docker push tdarvoux/flask-2:latest