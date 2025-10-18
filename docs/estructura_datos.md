# 📋 Especificación de Estructura de Datos

## Formato del Archivo

- **Tipo**: CSV (Comma-Separated Values)
- **Separador**: Punto y coma (`;`)
- **Codificación**: UTF-8
- **Líneas**: 251 (1 header + 250 registros)

## Especificación de Campos

### Identificadores
| Campo | Tipo | Longitud | Descripción | Ejemplo |
|-------|------|----------|-------------|---------|
| Contact Id | String | 20 | ID único alfanumérico | `ibMCUxRFJj96IZg8bQTX` |
| First Name | String | 1-50 | Nombre de pila | `María Elena` |
| Last Name | String | 1-50 | Apellido | `García López` |
| Name | String | 1-100 | Nombre completo | `María Elena García López` |

### Contacto
| Campo | Tipo | Formato | Descripción | Ejemplo |
|-------|------|---------|-------------|---------|
| Phone | String | +[código][número] | Teléfono internacional | `34672980208` |
| Email | String | RFC 5322 | Correo electrónico | `maria.garcia@empresa.com` |

### Metadatos Temporales
| Campo | Tipo | Formato | Descripción | Ejemplo |
|-------|------|---------|-------------|---------|
| Created | String | `MMM DD YYYY HH:MM AM/PM` | Fecha de creación | `Oct 15 2024 02:30 PM` |
| Last Activity | String | `MMM DD YYYY HH:MM AM/PM` | Última actividad | `Nov 20 2024 10:15 AM` |

### Segmentación
| Campo | Tipo | Valores | Descripción | Ejemplo |
|-------|------|---------|-------------|---------|
| Tags | String | Lista separada por comas | Origen y subcategoría | `Redes Sociales, LinkedIn` |
| Razón de Contacto | String | Predefinido | Motivo del contacto | `Interés en Metodología Lean` |

### Empresarial
| Campo | Tipo | Longitud | Descripción | Ejemplo |
|-------|------|----------|-------------|---------|
| Company Name | String | 0-100 | Nombre de la empresa | `Constructora ABC S.L.` |
| Country | String | 2-20 | País del contacto | `España` |

## Valores Predefinidos

### Orígenes de Leads
- **Ferias y Exposiciones**: CONSTRUTEC, BIM World, BBConstrumat, Feria Valencia, Madrid Building
- **Referidos**: Cliente Anterior, Recomendación, Referido Interno, Partner Estratégico
- **Redes Sociales**: LinkedIn, Facebook, Instagram, YouTube, Twitter
- **Web Directa**: Landing Page, Formulario Web, Blog, Newsletter, Webinar

### Razones de Contacto
- Interés en Metodología Lean
- Consulta sobre Eficiencia
- Solicitud de Presupuesto
- Información sobre Formación
- Interés en Consultoría
- Referido de Cliente
- Seguimiento de Feria
- Lead de Red Social
- Lead Web
- Seguimiento Comercial

### Países y Códigos
| País | Código | Distribución |
|------|--------|--------------|
| España | +34 | 61.6% |
| México | +52 | 14.0% |
| Argentina | +54 | 11.2% |
| Colombia | +57 | 6.4% |
| Chile | +56 | 3.6% |
| Perú | +51 | 1.2% |
| Francia | +33 | 1.2% |
| Portugal | +351 | 0.4% |
| Italia | +39 | 0.4% |
| Alemania | +49 | 0.2% |

## Validaciones de Datos

### Teléfonos
- Formato: `[código_país][número]` (sin +)
- Longitud: 9-15 dígitos
- Códigos válidos por país

### Emails
- Formato RFC 5322
- Dominios realistas
- Nombres de usuario coherentes

### Fechas
- Rango: Últimos 2 años
- Formato: `MMM DD YYYY HH:MM AM/PM`
- Coherencia temporal (Last Activity >= Created)

### Empresas
- 68.4% tienen empresa asociada
- Nombres realistas del sector construcción
- Tipos: Constructora, Promotora, Estudio de Arquitectura, etc.

## Calidad de Datos

### Completitud
- **Contact Id**: 100% completo
- **Nombres**: 100% completos
- **Email**: 100% completo
- **Phone**: 100% completo
- **Created**: 100% completo
- **Last Activity**: 74.4% completo
- **Company Name**: 68.4% completo
- **Tags**: 100% completo
- **Razón de Contacto**: 100% completo
- **Country**: 100% completo

### Consistencia
- Códigos telefónicos coinciden con país
- Fechas de actividad posteriores a creación
- Nombres coherentes con origen geográfico
- Emails con dominios apropiados por región
