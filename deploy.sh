#!/bin/bash

echo "Iniciando deploy..."

cd /home/ec2-user/app || exit

echo "Actualizando repo..."
git pull origin main

echo "Deteniendo contenedores..."
docker-compose down

echo "Levantando contenedores..."
docker-compose up -d --build

echo "Verificando resultado..."
if [ -f resultado.txt ]; then
  echo "resultado.txt generado correctamente"
else
  echo "ERROR: no se generó resultado.txt"
  exit 1
fi

echo "Deploy completado"