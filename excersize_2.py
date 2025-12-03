'''
🧪 Ejercicio A2 – Detección de duplicados por clave de negocio

Tienes registros de clientes de diferentes sistemas que pueden repetir el mismo email con IDs distintos:
'''

customers = [
    {"id": 1, "email": "a@example.com", "country": "US"},
    {"id": 2, "email": "b@example.com", "country": "CA"},
    {"id": 3, "email": "a@example.com", "country": "US"},
    {"id": 4, "email": "c@example.com", "country": "US"},
    {"id": 5, "email": "b@example.com", "country": "CA"},
]


'''
Escribe una función Que retorne una lista de emails que aparecen más de una vez (sin repetirlos):
["a@example.com", "b@example.com"]
'''

from typing import List, Dict, Any

def find_duplicate_emails(customers: List[Dict[str, Any]]) -> List[str]:
    seen = set()
    duplicates = set()

    for customer in customers:
        email = customer.get("email")
        if email in seen:
            duplicates.add(email)
        else:
            seen.add(email)

    return list(duplicates)

print(find_duplicate_emails(customers))


from collections import Counter

def find_duplicate_emails_optimized(customers):
    counts = Counter(c["email"] for c in customers)
    return [email for email, count in counts.items() if count > 1]

print(find_duplicate_emails_optimized(customers))
