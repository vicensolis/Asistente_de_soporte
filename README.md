# Agente de Soporte Técnico L1 con Validación de Políticas.
Agente de soporte técnico automatizado construido en Python utilizando la API de Google Gemini. Responde consultas de mesa de ayuda basándose exclusivamente en runbooks internos en formato Markdown, aplicando controles de seguridad contra Prompt Injection, prevención de alucinaciones y escalamiento automático a operadores humanos.
## Estructura del Proyecto

```text
Prueba_tecnica/
├── runbooks/           # Base de conocimiento  
├── agent.py            # Lógica principal del agente
├── eval.py             # Evaluación automatizada de políticas y formatos
├── questions.json      # Dataset de pruebas (casos normales, fuera de base, credenciales e inyección)
├── requirements.txt    # Dependencias del proyecto
├── .env                # Variables de entorno 
└── README.md           # Documentación del proyecto
```

Instalación y Ejecución
1) Instalar dependencias: 
        ```pip install -r requirements.txt``` 

2) Configurar la API Key: creas un archivo .env y pegas tu api key
        ```GEMINI_API_KEY= pegas tu api key aca```

3) Ejecutas el agente
        ```python agent.py```

4) Ejecutas las evaluaciones: 
        ```python eval.py```
