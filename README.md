# 🏗️ Lean Construction Leads - Dataset Sintético

## 📋 Descripción del Proyecto

Este proyecto forma parte de un ejercicio práctico del curso **BigBang** y contiene un generador de datos sintéticos para una consultora especializada en implementación de metodologías Lean en el sector de la construcción.

### 🎯 Objetivo
Crear una base de datos realista de leads (posibles clientes) que permita realizar ejercicios prácticos de análisis de datos, segmentación de clientes y estrategias de marketing digital.

## 📊 Dataset Incluido

- **250 contactos sintéticos** con datos realistas
- **Estructura compatible** con GoHighLevel CRM
- **Segmentación por origen** de leads
- **Distribución geográfica** diversa
- **Metadatos temporales** coherentes

### 📈 Distribución de Datos

| Origen | Cantidad | Porcentaje |
|--------|----------|------------|
| Ferias y Exposiciones | 72 | 28.8% |
| Redes Sociales | 69 | 27.6% |
| Referidos | 62 | 24.8% |
| Web Directa | 47 | 18.8% |

| País | Cantidad | Porcentaje |
|------|----------|------------|
| España | 154 | 61.6% |
| México | 35 | 14.0% |
| Argentina | 28 | 11.2% |
| Colombia | 16 | 6.4% |
| Chile | 9 | 3.6% |
| Otros | 8 | 3.2% |

## 🛠️ Estructura del Proyecto

```
lean-construction-leads/
├── README.md                           # Este archivo
├── generador_leads_lean.py            # Generador de datos sintéticos
├── leads_lean_consultora.csv          # Dataset de 250 contactos
├── requirements.txt                   # Dependencias Python
└── docs/                              # Documentación adicional
    └── estructura_datos.md            # Especificación de campos
```

## 🚀 Instalación y Uso

### Requisitos
- Python 3.7+
- pip (gestor de paquetes de Python)

### Instalación
```bash
# Clonar el repositorio
git clone https://github.com/[usuario]/lean-construction-leads.git
cd lean-construction-leads

# Instalar dependencias
pip install -r requirements.txt
```

### Generar Nuevos Datos
```bash
# Generar 250 contactos (por defecto)
python generador_leads_lean.py

# Modificar cantidad en el script
# Cambiar num_contactos=250 por el número deseado
```

## 📋 Estructura de Datos

### Campos del CSV
| Campo | Tipo | Descripción |
|-------|------|-------------|
| Contact Id | String | ID único del contacto (formato GoHighLevel) |
| First Name | String | Nombre |
| Last Name | String | Apellido |
| Name | String | Nombre completo |
| Phone | String | Teléfono con código internacional |
| Email | String | Correo electrónico |
| Created | String | Fecha de creación del contacto |
| Last Activity | String | Última actividad registrada |
| Tags | String | Etiquetas de segmentación |
| Razón de Contacto | String | Motivo del contacto |
| Company Name | String | Nombre de la empresa |
| Country | String | País del contacto |

### Segmentación por Origen
- **Ferias y Exposiciones**: CONSTRUTEC, BIM World, BBConstrumat, etc.
- **Referidos**: Clientes anteriores, recomendaciones, partners
- **Redes Sociales**: LinkedIn, Facebook, Instagram, YouTube, Twitter
- **Web Directa**: Landing pages, formularios, blog, newsletter

## 🎓 Casos de Uso para Análisis

### 1. Análisis de Segmentación
- Identificar canales más efectivos
- Análisis de conversión por origen
- Segmentación geográfica

### 2. Análisis Temporal
- Tendencias de captación por mes/trimestre
- Análisis de actividad de leads
- Patrones estacionales

### 3. Análisis de Calidad
- Leads con mayor probabilidad de conversión
- Análisis de completitud de datos
- Scoring de leads

### 4. Estrategias de Marketing
- Personalización por segmento
- Campañas dirigidas por origen
- Optimización de canales

## 🔧 Personalización

### Modificar Distribuciones
Edita las variables en `generador_leads_lean.py`:

```python
# Cambiar distribución por origen
origen = random.choices(
    list(TAGS_ORIGEN.keys()), 
    weights=[30, 25, 25, 20],  # Ajustar porcentajes
    k=1
)[0]

# Cambiar distribución geográfica
pais = random.choices(
    list(PAISES_CODIGOS.keys()),
    weights=[60, 15, 10, 8, 3, 2, 1, 0.5, 0.3, 0.2],  # Ajustar
    k=1
)[0]
```

### Añadir Nuevos Campos
1. Agregar campo a `headers` en `exportar_csv()`
2. Generar datos en `generar_contacto_lean()`
3. Actualizar documentación

## 📚 Metodología Lean en Construcción

Este dataset simula leads para una consultora que implementa:

- **Lean Construction**: Eliminación de desperdicios
- **BIM (Building Information Modeling)**: Gestión digital
- **5S**: Organización del lugar de trabajo
- **Value Stream Mapping**: Optimización de procesos
- **Just-in-Time**: Gestión de inventarios

## 🤝 Contribuciones

Este proyecto es parte de un ejercicio académico. Las contribuciones son bienvenidas:

1. Fork del repositorio
2. Crear rama para nueva funcionalidad
3. Commit de cambios
4. Push a la rama
5. Crear Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver `LICENSE` para más detalles.

## 👨‍💻 Autor

**Ejercicio del Curso BigBang**
- Generación de datos sintéticos para análisis
- Implementación de metodologías Lean
- Análisis de datos en construcción

## 📞 Contacto

Para preguntas sobre el dataset o el generador, crear un issue en el repositorio.

---

*Generado con ❤️ para el aprendizaje de análisis de datos en el sector construcción*
