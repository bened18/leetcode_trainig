'''
🧪 Ejercicio A1 – Normalización de registros (fechas, nulos, trimming)

Enunciado:
Te llega una lista de diccionarios representando filas de un CSV exportado desde un sistema viejo:
'''
records = [
    {"id": "1", "name": " Alice ", "signup_date": "2024/01/05", "country": "us"},
    {"id": "2", "name": "Bob", "signup_date": "05-01-2024", "country": "US"},
    {"id": "3", "name": "  charlie", "signup_date": "", "country": None},
]

'''
Debes escribir una función Que haga lo siguiente:
1. name: quitar espacios al inicio y final y capitalizar la primera letra de cada nombre (" charlie" → "Charlie").
2. signup_date: 
 - Acepta formatos "YYYY/MM/DD" y "DD-MM-YYYY".
 - Retorna todo en formato "YYYY-MM-DD".
 - Si viene vacío ("" o None), deja el valor como None.
3. country:
- Normalizar a mayúsculas ( "us" → "US" ).
- Si viene vacío o None, usar "UNKNOWN".
'''

from typing import List, Dict, Any, Optional
import datetime


def _normalize_date(value: Optional[str]) -> Optional[str]:
    """Normaliza fechas en formato YYYY/MM/DD o DD-MM-YYYY a YYYY-MM-DD."""
    if not value:
        return None

    value = value.strip()
    if not value:
        return None

    formats = ["%Y/%m/%d", "%d-%m-%Y"]
    for fmt in formats:
        try:
            dt = datetime.datetime.strptime(value, fmt)
            return dt.strftime("%Y-%m-%d")
        except ValueError:
            continue

    # Si ningún formato calza, podrías:
    # - lanzar error
    # - o retornar None
    # Aquí decido lanzar error para detectar datos malos.
    raise ValueError(f"Invalid date format: {value}")


def clean_users(records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    cleaned_records: List[Dict[str, Any]] = []

    for record in records:
        cleaned: Dict[str, Any] = {}

        # id (lo copiamos tal cual)
        cleaned["id"] = record.get("id")

        # name: strip + capitalización
        name = record.get("name", "")
        cleaned["name"] = name.strip().title() if name is not None else None

        # signup_date: normalizar formatos
        signup_date = record.get("signup_date")
        cleaned["signup_date"] = _normalize_date(signup_date)

        # country: upper o UNKNOWN
        country = record.get("country")
        if not country:
            cleaned["country"] = "UNKNOWN"
        else:
            cleaned["country"] = country.strip().upper()

        cleaned_records.append(cleaned)

    return cleaned_records

print(clean_users(records))