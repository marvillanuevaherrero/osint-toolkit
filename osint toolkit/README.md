# OSINT Toolkit

## Descripción
Una herramienta de recopilación de información (OSINT) que utiliza APIs y técnicas para obtener información sobre IPs, dominios, redes sociales y correos públicos. Ideal para análisis de objetivos en ciberseguridad.

## Tecnologías
- Python
- APIs: Shodan, Whois
- theHarvester

## Funcionalidades
1. Consultar Shodan y Whois para datos de IPs y dominios.
2. Extraer información de redes sociales y correos públicos.
3. Generar informes con los hallazgos.

## Instalación
1. Clona el repositorio:
   ```bash
   git clone https://github.com/tuusuario/OSINT-Toolkit.git
   cd OSINT-Toolkit
   ```

2. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```

## Uso
```bash
python main.py --ip 8.8.8.8 --domain example.com
```

## Estructura
```plaintext
OSINT-Toolkit/
├── README.md
├── requirements.txt
├── main.py
├── modules/
│   ├── shodan_api.py
│   ├── whois_lookup.py
│   ├── theharvester_integration.py
│   ├── social_media_scraper.py
├── reports/
│   └── example_report.txt
└── .gitignore
```

## Contribuir
¡Las contribuciones son bienvenidas! Abre un issue o haz un pull request.