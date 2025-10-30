# API Mini Tests with Python 🐍⚡

Este repositorio contiene un conjunto de pruebas automatizadas básicas para validar endpoints de la API pública [ReqRes](https://reqres.in/).  
El objetivo es demostrar buenas prácticas en pruebas de API utilizando **Python**, **pytest** y **requests**.

---

## 🚀 Tecnologías
- Python 3.11+
- pytest
- requests

---

## 📂 Estructura del proyecto
api-mini-tests-python/
│
├── test_api.py # Casos de prueba con pytest
├── requirements.txt # Dependencias del proyecto
└── README.md # Documentación

yaml
Copiar código

---

## 🧪 Casos de prueba incluidos
- **GET usuarios**: Validación de código de estado y campos de respuesta.  
- **POST login exitoso**: Creación de sesión con credenciales válidas.  
- **POST login fallido**: Manejo de error al omitir la contraseña.  

---

## ▶️ Ejecución
1. Clona el repositorio:
   ```bash
   git clone https://github.com/DavidHunter94/api-mini-tests-python.git
   cd api-mini-tests-python
Crea un entorno virtual (opcional pero recomendado):

bash
Copiar código
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
Instala dependencias:

bash
Copiar código
pip install -r requirements.txt
Corre los tests:

bash
Copiar código
pytest -v
📈 Próximos pasos (roadmap)
Añadir pruebas para métodos PUT y DELETE.

Validación de esquema JSON con librerías como pydantic o jsonschema.

Configurar CI/CD con GitHub Actions para ejecutar los tests en cada commit.

Ampliar documentación y reportes de pruebas.

👨‍💻 Autor
Víctor David Martínez (DavidHunter94)
