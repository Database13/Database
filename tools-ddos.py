
import os
import socket
import subprocess
import sys


WHITE = "\033[38;2;255;255;255m"
YELLOW = "\033[38;2;255;255;0m"
RESET = "\033[0m"

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_banner():
    banner = f"""
{YELLOW}
▕╮╭┻┻╮╭┻┻╮╭▕╮╲
▕╯┃╭╮┃┃╭╮┃╰▕╯╭▏
▕╭┻┻┻┛┗┻┻┛ ╰▏
▕╰━━━┓┈┈┈╭╮▕╭╮▏
▕╭╮╰┳┳┳┳╯╰╯▕╰╯▏
▕╰╯┈┗┛┗┛┈╭╮▕╮┈▏
{WHITE}FIXZMODS OFFICIAL DDOS{RESET}
"""
    print(banner)

def print_menu():
    menu = f"""
{WHITE}Toolkit kebutuhan ddos 
╰── ──╮
{YELLOW}              ╭⪼{WHITE} 1 cek IP dari url website target{RESET}
{YELLOW}              ╰⪼{WHITE} 2 port Scan target {RESET}
{YELLOW}              ╭⪼{WHITE} 3 ping website target{RESET}
{YELLOW}              ╰⪼{WHITE} 4 exit {RESET}
    """
    print(menu)

def get_ip_from_url():
    url = input(f"\n{WHITE}[?] Masukkan URL TARGET LU: {RESET}").strip()
    try:
        
        if url.startswith(('http://', 'https://')):
            url = url.split('://', 1)[1]
        
        url = url.split('/')[0]
        
        ip = socket.gethostbyname(url)
        print(f"{YELLOW}[+] IP Address dari {WHITE}{url}{YELLOW}: {WHITE}{ip}{RESET}")
    except socket.gaierror:
        print(f"{YELLOW}[!] Error: Gak bisa resolve domain {WHITE}{url}{RESET}")
    except Exception as e:
        print(f"{YELLOW}[!] Error: {WHITE}{e}{RESET}")

def port_scan():
    target = input(f"\n{WHITE}[?] Masukkan target (IP/domain): {RESET}").strip()
    ports = [21, 22, 23, 25, 53, 80, 110, 443, 993, 995, 8080, 8443]
    
    print(f"{YELLOW}[*] Scanning port untuk {WHITE}{target}{YELLOW}...{RESET}")
    
    try:
        
        target_ip = socket.gethostbyname(target)
        print(f"{YELLOW}[*] Target IP: {WHITE}{target_ip}{RESET}\n")
        
        for port in ports:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(2)
            result = sock.connect_ex((target_ip, port))
            if result == 0:
                print(f"{YELLOW}[+] Port {WHITE}{port}{YELLOW} terbuka{RESET}")
            sock.close()
    except socket.gaierror:
        print(f"{YELLOW}[!] Error: Gak bisa resolve host {WHITE}{target}{RESET}")
    except Exception as e:
        print(f"{YELLOW}[!] Error: {WHITE}{e}{RESET}")

def ping_target():
    target = input(f"\n{WHITE}[?] Masukkan target: {RESET}").strip()
    try:
        print(f"{YELLOW}[*] Pinging {WHITE}{target}{YELLOW}...{RESET}\n")
      
        param = '-n' if os.name == 'nt' else '-c'
        count = '4' if os.name != 'nt' else '4'
        subprocess.run(['ping', param, count, target])
    except Exception as e:
        print(f"{YELLOW}[!] Error: {WHITE}{e}{RESET}")

def main():
    while True:
        clear_screen()
        print_banner()
        print_menu()
        
        choice = input(f"\n{YELLOW}pilih menu yang Lo mau : {RESET}").strip()
        
        if choice == '1':
            get_ip_from_url()
        elif choice == '2':
            port_scan()
        elif choice == '3':
            ping_target()
        elif choice == '4':
            print(f"\n{YELLOW}[+] Exit...{RESET}")
            sys.exit()
        else:
            print(f"\n{YELLOW}[!] Pilihan gak valid!{RESET}")
        
        input(f"\n{YELLOW}[Tekan Enter untuk melanjutkan...]{RESET}")

if __name__ == "__main__":
    main()