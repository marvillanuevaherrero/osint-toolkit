import argparse
from modules.shodan_api import query_shodan
from modules.whois_lookup import query_whois

def main():
    parser = argparse.ArgumentParser(description="OSINT Toolkit")
    parser.add_argument("--ip", help="Dirección IP a analizar")
    parser.add_argument("--domain", help="Dominio a analizar")
    args = parser.parse_args()

    if args.ip:
        print(f"Consultando información para la IP: {args.ip}")
        query_shodan(args.ip)

    if args.domain:
        print(f"Consultando información para el dominio: {args.domain}")
        query_whois(args.domain)

if __name__ == "__main__":
    main()