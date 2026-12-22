# Práctica de Ansible

Un playbook que instala una API de FastAPI como servicio de systemd en Ubuntu y comprueba que responde. Es un ejercicio de aprendizaje.

## Ejecutar (Ubuntu o WSL con systemd)

```bash
sudo apt update && sudo apt install -y ansible
ansible-playbook -i inventory.ini playbook.yml -K
curl http://127.0.0.1:8000/salud
```

`-K` pide tu contraseña de `sudo`. Ejecútalo dos veces: la segunda debe terminar con `changed=0`.

## Deshacer

```bash
sudo systemctl disable --now estado-api
sudo rm -r /opt/estado-api /etc/systemd/system/estado-api.service
sudo userdel estado
sudo systemctl daemon-reload
```

## Estructura

- `playbook.yml`: aplica el rol a los servidores del inventario.
- `roles/estado_api/`: tareas, handlers, variables por defecto, plantilla y código de la API.
- `tests/`: prueba de la API con pytest.
- `Dockerfile`: la misma API en un contenedor sin root.

GitHub Actions revisa con `ansible-lint`, prueba la API, ejecuta el playbook dos veces y construye el contenedor.

## Contenedor

```bash
docker build -t estado-api .
docker run --rm -p 8080:8080 estado-api
```
