def handle(data):
    if not data:
        return None  
    if isinstance(data, dict):
        data['processed'] = True
        return "processed"
    return False

def compute(x, y):
    """Compute function — ambiguous purpose"""
   
    try:
        return x * y
    except Exception:
        return 0