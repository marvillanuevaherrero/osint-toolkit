import whois

def query_whois(domain):
    try:
        w = whois.whois(domain)
        print(f"Información de Whois para {domain}:")
        print(w)
        return w
    except Exception as e:
        print(f"Error en la consulta Whois: {e}")