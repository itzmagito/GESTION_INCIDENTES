# Placeholder para cliente de DB. En producción aquí se conectaría a PostgreSQL, MySQL, etc.
# Por ahora se usa una lista en memoria para persistencia temporal si se necesita.

tickets_store = []

def save_ticket(ticket: dict):
    tickets_store.append(ticket)
    return ticket

def list_tickets():
    return tickets_store
