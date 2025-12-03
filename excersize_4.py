'''
🧪 Ejercicio A4 – Validación antes de migrar (filtros)

Recibes una lista de transacciones:
'''

transactions = [
    {"id": 1, "user_id": 1, "amount": 50,   "currency": "USD"},
    {"id": 2, "user_id": 2, "amount": -10,  "currency": "USD"},
    {"id": 3, "user_id": 3, "amount": 0,    "currency": "EUR"},
    {"id": 4, "user_id": 4, "amount": 100,  "currency": "usd"},
    {"id": 5, "user_id": 5, "amount": 200,  "currency": None},
]

'''
Reglas:

Solo son válidas las transacciones con:
- amount > 0
- currency no nulo y en ["USD", "EUR"] (case-insensitive, o sea "usd" → "USD").

Devuelve una tupla (validas, rechazadas).
'''

'''
from typing import List, Dict, Any, Tuple

def validate_transactions(transactions: List[Dict[str, Any]]) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    
    final_transactions = ()
    
    valid: List[Dict[str, Any]] = []
    rejected: List[Dict[str, Any]] = []
    
    for transaction in transactions:
        
        valid_temp: Dict[str, Any] = {}
        rejected_temp: Dict[str, Any] = {}
        
        amount = transaction.get('amount')
        currency = transaction.get('currency')
        
        if amount > 0:
            valid_temp['id'] = transaction.get('id')
            valid_temp['user_id'] = transaction.get('user_id')
            valid_temp['amount'] = amount
            valid_temp['currency'] = currency
            valid.append(valid_temp)
        else:
            rejected_temp['id'] = transaction.get('id')
            rejected_temp['user_id'] = transaction.get('user_id')
            rejected_temp['amount'] = amount
            rejected_temp['currency'] = currency
            rejected.append(rejected_temp)

    final_transactions = valid + rejected
    print(final_transactions)
'''
    



from typing import List, Dict, Any, Tuple


def validate_transactions(transactions: List[Dict[str, Any]]) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    valid: List[Dict[str, Any]] = []
    rejected: List[Dict[str, Any]] = []

    for tx in transactions:
        amount = tx.get("amount")
        currency = tx.get("currency")

        # Normalizar currency (si existe)
        normalized_currency = None
        if currency is not None:
            normalized_currency = str(currency).upper().strip()

        # Regla de validación
        is_valid = (
            isinstance(amount, (int, float)) and
            amount > 0 and
            normalized_currency in ("USD", "EUR")
        )

        # Creamos una copia para no mutar el original
        tx_clean = {
            "id": tx.get("id"),
            "user_id": tx.get("user_id"),
            "amount": amount,
            "currency": normalized_currency,
        }

        if is_valid:
            valid.append(tx_clean)
        else:
            rejected.append(tx_clean)

    return valid, rejected


valid, rejected = validate_transactions(transactions)
print("VALID:", valid)
print("REJECTED:", rejected)
