#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generador de datos ficticios para consultora Lean en construcción
Basado en estructura de GoHighLevel export
"""

import random
import csv
from datetime import datetime, timedelta
from faker import Faker
import uuid

# Configurar Faker para múltiples idiomas
fake_es = Faker('es_ES')
fake_en = Faker('en_US')
fake_mx = Faker('es_MX')

# Datos específicos del sector construcción
TIPOS_EMPRESA = [
    "Constructora", "Promotora Inmobiliaria", "Estudio de Arquitectura", 
    "Ingeniería Civil", "Consultora Técnica", "Empresa de Rehabilitación",
    "Constructor Residencial", "Constructor Comercial", "Constructor Industrial",
    "Empresa de Obras Públicas", "Gestora de Proyectos", "Desarrolladora"
]

ESCALAS_PROYECTO = [
    "Residencial Unifamiliar", "Residencial Colectivo", "Comercial Pequeño",
    "Comercial Grande", "Industrial", "Obras Públicas", "Rehabilitación",
    "Infraestructura", "Edificios Singulares"
]

PAISES_CODIGOS = {
    "España": "+34",
    "México": "+52", 
    "Argentina": "+54",
    "Colombia": "+57",
    "Chile": "+56",
    "Perú": "+51",
    "Francia": "+33",
    "Alemania": "+49",
    "Italia": "+39",
    "Portugal": "+351"
}

RAZONES_CONTACTO = [
    "Interés en Metodología Lean", "Consulta sobre Eficiencia", "Solicitud de Presupuesto",
    "Información sobre Formación", "Interés en Consultoría", "Referido de Cliente",
    "Seguimiento de Feria", "Lead de Red Social", "Lead Web", "Seguimiento Comercial"
]

TAGS_ORIGEN = {
    "Ferias y Exposiciones": ["CONSTRUTEC", "BIM World", "BBConstrumat", "Feria Valencia", "Madrid Building"],
    "Referidos": ["Cliente Anterior", "Recomendación", "Referido Interno", "Partner Estratégico"],
    "Redes Sociales": ["LinkedIn", "Facebook", "Instagram", "YouTube", "Twitter"],
    "Web Directa": ["Landing Page", "Formulario Web", "Blog", "Newsletter", "Webinar"]
}

def generar_contacto_lean():
    """Genera un contacto ficticio para consultora Lean construcción"""
    
    # Seleccionar origen del lead
    origen = random.choices(
        list(TAGS_ORIGEN.keys()), 
        weights=[30, 25, 25, 20], 
        k=1
    )[0]
    
    # Seleccionar país
    pais = random.choices(
        list(PAISES_CODIGOS.keys()),
        weights=[60, 15, 10, 8, 3, 2, 1, 0.5, 0.3, 0.2],
        k=1
    )[0]
    
    # Generar datos según país
    if pais == "España":
        faker = fake_es
    elif pais in ["México"]:
        faker = fake_mx
    else:
        faker = fake_en
    
    # Datos personales
    first_name = faker.first_name()
    last_name = faker.last_name()
    name = f"{first_name} {last_name}"
    email = faker.email()
    
    # Teléfono con código del país
    codigo = PAISES_CODIGOS[pais].replace("+", "")
    phone = f"{codigo}{random.randint(600000000, 999999999)}"
    
    # Generar ID único estilo GoHighLevel
    contact_id = ''.join(random.choices('ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789', k=20))
    
    # Fecha de creación (últimos 2 años)
    fecha_creacion = faker.date_between(start_date='-2y', end_date='today')
    fecha_str = fecha_creacion.strftime("%b %d %Y %I:%M %p")
    
    # Última actividad (70% tienen actividad)
    if random.random() < 0.7:
        dias_atras = random.randint(1, 90)
        ultima_actividad = fecha_creacion + timedelta(days=dias_atras)
        last_activity = ultima_actividad.strftime("%b %d %Y %I:%M %p")
    else:
        last_activity = ""
    
    # Tags según origen
    tag_especifico = random.choice(TAGS_ORIGEN[origen])
    tags = f"{origen}, {tag_especifico}"
    
    # Razón de contacto
    razon = random.choice(RAZONES_CONTACTO)
    
    # Empresa
    tipo_empresa = random.choice(TIPOS_EMPRESA)
    if random.random() < 0.3:  # 30% sin empresa
        company_name = ""
    else:
        company_name = f"{tipo_empresa} {faker.company_suffix()}"
    
    return {
        'Contact Id': contact_id,
        'First Name': first_name,
        'Last Name': last_name,
        'Name': name,
        'Phone': phone,
        'Email': email,
        'Created': fecha_str,
        'Last Activity': last_activity,
        'Tags': tags,
        'Razón de Contacto': razon,
        'Company Name': company_name,
        'Country': pais
    }

def generar_base_datos_lean(num_contactos=250):
    """Genera base de datos completa de leads Lean"""
    
    print(f"Generando {num_contactos} contactos para consultora Lean...")
    
    contactos = []
    for i in range(num_contactos):
        if (i + 1) % 50 == 0:
            print(f"Generados {i + 1} contactos...")
        contactos.append(generar_contacto_lean())
    
    return contactos

def exportar_csv(contactos, nombre_archivo="leads_lean_consultora.csv"):
    """Exporta los contactos a CSV con formato GoHighLevel"""
    
    if not contactos:
        print("No hay contactos para exportar")
        return
    
    # Headers del CSV original
    headers = [
        'Contact Id', 'First Name', 'Last Name', 'Name', 'Phone', 'Email',
        'Created', 'Last Activity', 'Tags', 'Razón de Contacto', 'Company Name', 'Country'
    ]
    
    with open(nombre_archivo, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=headers, delimiter=';')
        writer.writeheader()
        writer.writerows(contactos)
    
    print(f"[OK] Exportados {len(contactos)} contactos a {nombre_archivo}")

def generar_estadisticas(contactos):
    """Genera estadísticas de la base de datos"""
    
    print("\n[ESTADISTICAS] BASE DE DATOS")
    print("=" * 50)
    
    # Por origen
    origenes = {}
    for contacto in contactos:
        origen = contacto['Tags'].split(',')[0]
        origenes[origen] = origenes.get(origen, 0) + 1
    
    print("\n[ORIGEN] Distribución por Origen:")
    for origen, cantidad in sorted(origenes.items(), key=lambda x: x[1], reverse=True):
        porcentaje = (cantidad / len(contactos)) * 100
        print(f"  {origen}: {cantidad} ({porcentaje:.1f}%)")
    
    # Por país
    paises = {}
    for contacto in contactos:
        pais = contacto['Country']
        paises[pais] = paises.get(pais, 0) + 1
    
    print("\n[PAIS] Distribución por País:")
    for pais, cantidad in sorted(paises.items(), key=lambda x: x[1], reverse=True):
        porcentaje = (cantidad / len(contactos)) * 100
        print(f"  {pais}: {cantidad} ({porcentaje:.1f}%)")
    
    # Con actividad
    con_actividad = sum(1 for c in contactos if c['Last Activity'])
    print(f"\n[ACTIVIDAD] Contactos con última actividad: {con_actividad} ({(con_actividad/len(contactos)*100):.1f}%)")
    
    # Con empresa
    con_empresa = sum(1 for c in contactos if c['Company Name'])
    print(f"[EMPRESA] Contactos con empresa: {con_empresa} ({(con_empresa/len(contactos)*100):.1f}%)")

if __name__ == "__main__":
    # Generar 250 contactos
    contactos = generar_base_datos_lean(250)
    
    # Exportar a CSV
    exportar_csv(contactos)
    
    # Mostrar estadísticas
    generar_estadisticas(contactos)
    
    print(f"\n[OK] Base de datos generada exitosamente con {len(contactos)} contactos")
