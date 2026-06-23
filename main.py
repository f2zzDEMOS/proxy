import requests
import time
import concurrent.futures
import json
import os
import random
from colorama import init, Fore, Style
import urllib3
import re

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
init(autoreset=True)

# Источники SOCKS прокси (SOCKS4 + SOCKS5)
SOCKS_SOURCES = [
    "https://api.proxyscrape.com/v2/?request=displayproxies&protocol=socks5&timeout=10000&country=all&anonymity=all",
    "https://api.proxyscrape.com/v2/?request=displayproxies&protocol=socks4&timeout=10000&country=all",
    "https://www.proxy-list.download/api/v1/get?type=socks5",
    "https://www.proxy-list.download/api/v1/get?type=socks4",
    "https://raw.githubusercontent.com/ShiftyTR/Proxy-List/master/socks5.txt",
    "https://raw.githubusercontent.com/monosans/proxy-list/main/proxies/socks5.txt",
    "https://raw.githubusercontent.com/TheSpeedX/PROXY-List/master/socks5.txt",
    "https://raw.githubusercontent.com/roosterkid/openproxylist/main/SOCKS5_RAW.txt",
    "https://raw.githubusercontent.com/monosans/proxy-list/main/proxies_anonymous/socks5.txt",
    "https://raw.githubusercontent.com/UptimerBot/proxy-list/main/proxies/socks5.txt",
    "https://raw.githubusercontent.com/proxifly/free-proxy-list/main/proxies/socks5/data.txt",
    "https://raw.githubusercontent.com/jetkai/proxy-list/main/online-proxies/txt/proxies-socks5.txt",
    "https://raw.githubusercontent.com/mmpx12/proxy-list/master/socks5.txt",
    "https://raw.githubusercontent.com/ALittleCupOfCoffee/proxy-list/main/socks5.txt",
    "https://raw.githubusercontent.com/Obi-Dann/proxy-list/main/socks5.txt",
    "https://raw.githubusercontent.com/hookzof/socks5_list/master/proxy.txt",
    "https://raw.githubusercontent.com/BlackSnowDot/proxylist-update-every-minute/main/socks.txt",
    "https://raw.githubusercontent.com/BlackSnowDot/proxylist-update-every-minute/main/socks-anonymous.txt",
    "https://raw.githubusercontent.com/ShiftyTR/Proxy-List/master/socks4.txt",
    "https://raw.githubusercontent.com/monosans/proxy-list/main/proxies/socks4.txt",
    "https://raw.githubusercontent.com/TheSpeedX/PROXY-List/master/socks4.txt",
    "https://raw.githubusercontent.com/roosterkid/openproxylist/main/SOCKS4_RAW.txt",
    "https://raw.githubusercontent.com/UptimerBot/proxy-list/main/proxies/socks4.txt",
    "https://raw.githubusercontent.com/proxifly/free-proxy-list/main/proxies/socks4/data.txt",
    "https://raw.githubusercontent.com/jetkai/proxy-list/main/online-proxies/txt/proxies-socks4.txt",
    "https://raw.githubusercontent.com/mmpx12/proxy-list/master/socks4.txt",
    "https://raw.githubusercontent.com/ALittleCupOfCoffee/proxy-list/main/socks4.txt",
    "https://raw.githubusercontent.com/Obi-Dann/proxy-list/main/socks4.txt",
    "https://raw.githubusercontent.com/BlackSnowDot/proxylist-update-every-minute/main/socks4.txt",
    "https://raw.githubusercontent.com/BlackSnowDot/proxylist-update-every-minute/main/socks4-anonymous.txt",
]

# Источники HTTP/HTTPS прокси
HTTP_SOURCES = [
    "https://api.proxyscrape.com/v2/?request=displayproxies&protocol=http&timeout=10000&country=all&ssl=yes&anonymity=all",
    "https://api.proxyscrape.com/v2/?request=displayproxies&protocol=http&timeout=10000&country=all&ssl=no&anonymity=all",
    "https://www.proxy-list.download/api/v1/get?type=http",
    "https://www.proxy-list.download/api/v1/get?type=https",
    "https://raw.githubusercontent.com/TheSpeedX/PROXY-List/master/http.txt",
    "https://raw.githubusercontent.com/ShiftyTR/Proxy-List/master/http.txt",
    "https://raw.githubusercontent.com/monosans/proxy-list/main/proxies/http.txt",
    "https://raw.githubusercontent.com/clarketm/proxy-list/master/proxy-list-raw.txt",
    "https://raw.githubusercontent.com/sunny9577/proxy-scraper/master/proxies.txt",
    "https://raw.githubusercontent.com/proxifly/free-proxy-list/main/proxies/all/data.txt",
    "https://raw.githubusercontent.com/UptimerBot/proxy-list/main/proxies/http.txt",
    "https://raw.githubusercontent.com/UptimerBot/proxy-list/main/proxies/https.txt",
    "https://raw.githubusercontent.com/roosterkid/openproxylist/main/HTTPS_RAW.txt",
    "https://raw.githubusercontent.com/roosterkid/openproxylist/main/HTTP_RAW.txt",
    "https://raw.githubusercontent.com/monosans/proxy-list/main/proxies_anonymous/http.txt",
    "https://raw.githubusercontent.com/jetkai/proxy-list/main/online-proxies/txt/proxies-http.txt",
    "https://raw.githubusercontent.com/mmpx12/proxy-list/master/http.txt",
    "https://raw.githubusercontent.com/ALittleCupOfCoffee/proxy-list/main/http.txt",
    "https://raw.githubusercontent.com/Obi-Dann/proxy-list/main/http.txt",
    "https://raw.githubusercontent.com/BlackSnowDot/proxylist-update-every-minute/main/http.txt",
    "https://raw.githubusercontent.com/BlackSnowDot/proxylist-update-every-minute/main/http-elite.txt",
    "https://raw.githubusercontent.com/BlackSnowDot/proxylist-update-every-minute/main/http-anonymous.txt",
    "https://raw.githubusercontent.com/BlackSnowDot/proxylist-update-every-minute/main/https.txt",
]

JSON_FILES = {
    "socks": "socks_proxies.json",
    "http": "http_proxies.json"
}
TXT_FILES = {
    "socks": "socks_proxies.txt",
    "http": "http_proxies.txt"
}

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def get_real_ip():
    """Получает реальный IP с множественными попытками"""
    ip_sources = [
        "https://api.ipify.org?format=json",
        "https://ipinfo.io/json",
        "https://httpbin.org/ip",
    ]
    for url in ip_sources:
        try:
            resp = requests.get(url, timeout=10, verify=False)
            if resp.status_code == 200:
                data = resp.json()
                ip = data.get("ip") or data.get("origin")
                if ip:
                    return ip
        except Exception:
            continue
    return None

def get_country(ip):
    """Определяет страну по IP"""
    try:
        resp = requests.get(f"https://ipapi.co/{ip}/json/", timeout=5, verify=False)
        if resp.status_code == 200:
            return resp.json().get("country_name", "Unknown")
    except Exception:
        pass
    return "Unknown"

def validate_proxy(proxy_str):
    """Валидирует формат прокси IP:PORT"""
    try:
        proxy_str = proxy_str.strip()
        if not proxy_str or proxy_str.startswith('#') or proxy_str.startswith('/'):
            return None

        # Убираем протокол если есть
        if '://' in proxy_str:
            proxy_str = proxy_str.split('://')[1]
        
        # Убираем лишние символы в конце
        proxy_str = proxy_str.split(' ')[0].split('\t')[0]
        
        parts = proxy_str.split(':')
        if len(parts) != 2:
            return None
        
        ip, port = parts[0].strip(), parts[1].strip()
        
        # Убираем нецифровые символы из порта
        port = re.sub(r'[^0-9]', '', port)
        
        if not ip or not port:
            return None
        
        if not port.isdigit() or not (1 <= int(port) <= 65535):
            return None
        
        # Базовая проверка IP
        ip_parts = ip.split('.')
        if len(ip_parts) != 4:
            return None
        
        for part in ip_parts:
            if not part.isdigit() or not (0 <= int(part) <= 255):
                return None
        
        return f"{ip}:{port}"
    except Exception:
        return None

def fetch_proxies(proxy_type):
    """Загружает прокси из всех источников"""
    proxies = set()
    if proxy_type == "socks":
        sources = SOCKS_SOURCES
    else:
        sources = HTTP_SOURCES

    for url in sources:
        try:
            headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
            resp = requests.get(url, headers=headers, timeout=15, verify=False)
            
            if resp.status_code == 200:
                lines = resp.text.split('\n')
                for line in lines:
                    validated = validate_proxy(line)
                    if validated:
                        proxies.add(validated)
        except Exception:
            pass

    return list(proxies)

def check_proxy(proxy, real_ip, proxy_type):
    """Проверяет прокси с улучшенной обработкой ошибок"""
    max_retries = 2
    for attempt in range(max_retries):
        try:
            if proxy_type == "socks":
                # Пробуем SOCKS5, потом SOCKS4
                for socks_version in ["socks5", "socks4"]:
                    try:
                        proxy_url = f"{socks_version}://{proxy}"
                        proxies_dict = {"http": proxy_url, "https": proxy_url}
                        
                        start = time.time()
                        resp = requests.get(
                            "https://api.ipify.org?format=json",
                            proxies=proxies_dict,
                            timeout=10,
                            verify=False
                        )
                        
                        if resp.status_code == 200:
                            elapsed = round(time.time() - start, 3)
                            data = resp.json()
                            proxy_ip = data.get("ip")
                            
                            if proxy_ip and proxy_ip != real_ip:
                                country = get_country(proxy_ip)
                                return {
                                    "proxy": proxy,
                                    "ip": proxy_ip,
                                    "country": country,
                                    "time": elapsed,
                                    "anonymity": "UNKNOWN",
                                    "type": socks_version,
                                    "protocol": proxy_type
                                }
                    except Exception:
                        continue
            else:
                # HTTP/HTTPS прокси
                proxy_url = f"http://{proxy}"
                proxies_dict = {"http": proxy_url, "https": proxy_url}
                
                start = time.time()
                resp = requests.get(
                    "https://api.ipify.org?format=json",
                    proxies=proxies_dict,
                    timeout=10,
                    verify=False
                )
                
                if resp.status_code == 200:
                    elapsed = round(time.time() - start, 3)
                    data = resp.json()
                    proxy_ip = data.get("ip")
                    
                    if proxy_ip and proxy_ip != real_ip:
                        country = get_country(proxy_ip)
                        
                        # Проверяем анонимность
                        anonymity = "ANONYMOUS"
                        try:
                            hdr = requests.get(
                                "https://httpbin.org/headers",
                                proxies=proxies_dict,
                                timeout=5,
                                verify=False
                            )
                            if hdr.status_code == 200:
                                headers = hdr.json().get('headers', {})
                                if 'X-Forwarded-For' not in headers and 'Via' not in headers:
                                    anonymity = "ELITE"
                        except Exception:
                            pass
                        
                        return {
                            "proxy": proxy,
                            "ip": proxy_ip,
                            "country": country,
                            "time": elapsed,
                            "anonymity": anonymity,
                            "type": "http",
                            "protocol": proxy_type
                        }
        except Exception:
            continue

    return None

def show_progress(current, total, working_count):
    """Показывает прогресс-бар"""
    percentage = int((current / total) * 100)
    filled = int((current / total) * 50)
    bar = '█' * filled + '░' * (50 - filled)
    print(f'\r{Fore.CYAN}    [{bar}] {percentage:>3}% ({current:>5}/{total}) Рабочих: {working_count}', end='', flush=True)
    if current == total:
        print()

def save_to_txt(proxy_type, working, total_checked):
    """Сохраняет прокси в текстовый файл с форматированием"""
    txt_file = TXT_FILES[proxy_type]
    try:
        with open(txt_file, 'w', encoding='utf-8') as f:
            # Заголовок
            f.write("=" * 70 + "\n")
            f.write(f"  РАБОЧИЕ {proxy_type.upper()} ПРОКСИ\n")
            f.write(f"  Дата: {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"  Всего проверено: {total_checked}\n")
            f.write(f"  Найдено рабочих: {len(working)}\n")
            f.write("=" * 70 + "\n\n")
            
            # Таблица прокси
            f.write(f"{'N': <5} {'Прокси': <25} {'Страна': <15} {'Тип': <8} {'Анонимность': <12} {'Время': <8}\n")
            f.write("-" * 70 + "\n")
            
            for i, p in enumerate(working, 1):
                anon = p.get('anonymity', 'UNKNOWN')
                ptype = p.get('type', 'unknown').upper()
                f.write(f"{i: <5} {p['proxy']: <25} {p['country']: <15} {ptype: <8} {anon: <12} {p['time']: <8}\n")
            
            f.write("\n" + "=" * 70 + "\n")
            f.write("  ПРОСТОЙ СПИСОК (для копирования)\n")
            f.write("=" * 70 + "\n\n")
            
            # Простой список для копирования
            for p in working:
                f.write(f"{p['proxy']}\n")
        
        return True
    except Exception:
        return False

def find_proxies(proxy_type):
    """Поиск прокси с прогресс-баром и выбором количества"""
    clear_screen()
    print(f"\n{Fore.CYAN}{'='*70}")
    print(f"{Fore.CYAN}  ПОИСК {proxy_type.upper()} ПРОКСИ")
    print(f"{'='*70}\n")
    real_ip = get_real_ip()
    if not real_ip:
        print(f"{Fore.RED}[-] Нет интернета!")
        input("Enter...")
        return
        
    print(f"{Fore.GREEN}[+] Ваш IP: {real_ip}\n")

    sources_count = len(SOCKS_SOURCES if proxy_type == "socks" else HTTP_SOURCES)
    print(f"{Fore.CYAN}[*] Загрузка из {sources_count} источников...")

    all_proxies = fetch_proxies(proxy_type)
    print(f"{Fore.CYAN}[*] Найдено {len(all_proxies)} уникальных прокси")

    if len(all_proxies) == 0:
        print(f"{Fore.RED}[-] Не удалось загрузить прокси")
        input("Enter...")
        return

    # === НОВАЯ ФУНКЦИЯ: ВЫБОР КОЛИЧЕСТВА ПРОКСИ ===
    while True:
        try:
            limit_input = input(f"\n{Fore.YELLOW}Сколько прокси проверить? (0 или Enter = все {len(all_proxies)}): {Fore.WHITE}").strip()
            if not limit_input or limit_input == '0':
                check_limit = len(all_proxies)
            else:
                check_limit = int(limit_input)
                if check_limit < 0:
                    check_limit = len(all_proxies)
            break
        except ValueError:
            print(f"{Fore.RED}Пожалуйста, введите корректное число.{Fore.WHITE}")
    
    if check_limit < len(all_proxies):
        # Перемешиваем, чтобы проверять случайные прокси, а не только первые из списка
        random.shuffle(all_proxies)
        all_proxies = all_proxies[:check_limit]
        print(f"{Fore.CYAN}[*] Выбрано для проверки: {len(all_proxies)} прокси (случайные)")
    else:
        print(f"{Fore.CYAN}[*] Будут проверены все {len(all_proxies)} прокси")
    # ==============================================

    print(f"\n{Fore.CYAN}[*] Проверка работоспособности...\n")

    working = []
    total = len(all_proxies)

    with concurrent.futures.ThreadPoolExecutor(max_workers=40) as executor:
        futures = {executor.submit(check_proxy, p, real_ip, proxy_type): p for p in all_proxies}
        
        for i, future in enumerate(concurrent.futures.as_completed(futures), 1):
            res = future.result()
            if res:
                working.append(res)
            
            show_progress(i, total, len(working))

    print()

    if not working:
        print(f"\n{Fore.RED}[-] Ничего не найдено. ")
        input("Enter...")
        return

    working.sort(key=lambda x: x['time'])
    json_file = JSON_FILES[proxy_type]
    txt_file = TXT_FILES[proxy_type]

    # Сохраняем в JSON
    try:
        with open(json_file, 'w', encoding='utf-8') as f:
            json.dump(working[:100], f, indent=4, ensure_ascii=False)
    except Exception as e:
        print(f"{Fore.RED}[-] Ошибка сохранения JSON: {e}")

    # Сохраняем в TXT
    if save_to_txt(proxy_type, working[:100], total):
        print(f"{Fore.GREEN}[+] Сохранено в {txt_file}")
    else:
        print(f"{Fore.RED}[-] Ошибка сохранения TXT")

    print(f"\n{Fore.GREEN}{'='*70}")
    print(f"{Fore.GREEN}  [OK] УСПЕШНО!")
    print(f"{'='*70}")
    print(f"  Всего проверено: {total}")
    print(f"  Найдено рабочих: {len(working)}")
    print(f"  Сохранено топ-100")
    print(f"\n  Топ-5 самых быстрых:")
    for i, p in enumerate(working[:5], 1):
        anon = p.get('anonymity', 'UNKNOWN')
        ptype = p.get('type', 'unknown')
        print(f"    {i}. {p['proxy']} - {p['country']} - {ptype.upper()} - {anon} - {p['time']}s")
    print(f"{'='*70}\n")

    input("Enter...")

def view_proxies(proxy_type):
    """Просмотр рабочих прокси"""
    clear_screen()
    txt_file = TXT_FILES[proxy_type]
    json_file = JSON_FILES[proxy_type]
    # Пробуем загрузить из TXT или JSON
    data = None

    if os.path.exists(json_file):
        try:
            with open(json_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
        except Exception as e:
            print(f"{Fore.RED}[-] Ошибка загрузки {json_file}: {e}")
            input("Enter...")
            return

    if not data:
        print(f"\n{Fore.RED}[-] Сначала найдите {proxy_type.upper()} прокси")
        input("Enter...")
        return

    print(f"\n{Fore.CYAN}{'='*70}")
    print(f"{Fore.CYAN}  СПИСОК РАБОЧИХ {proxy_type.upper()} ПРОКСИ")
    print(f"{'='*70}\n")

    print(f"{Fore.YELLOW}{'N': <4} {'Прокси': <25} {'Страна': <15} {'Тип': <8} {'Анонимность': <12} {'Время': <8}")
    print(f"{Fore.CYAN}{'-'*70}")

    for i, p in enumerate(data, 1):
        color = Fore.GREEN if p.get('anonymity') == 'ELITE' else Fore.YELLOW
        icon = "[E]" if p.get('anonymity') == 'ELITE' else "[A]" if p.get('anonymity') == 'ANONYMOUS' else "[?]"
        ptype = p.get('type', 'unknown').upper()
        print(f"{Fore.WHITE}{i: <4} {p['proxy']: <25} {p['country']: <15} {ptype: <8} {color}{icon} {p.get('anonymity', 'UNKNOWN'): <8} {p['time']: <8}")

    print(f"\n{Fore.YELLOW}[i] Всего доступно: {len(data)}")
    print(f"{Fore.YELLOW}[i] Подробный список в файле: {txt_file}")
    input("Enter...")

def main_menu():
    while True:
        clear_screen()
        print(f"\n{Fore.CYAN}{'='*70}")
        print(f"{Fore.CYAN}  МЕНЕДЖЕР ПРОКСИ")
        print(f"{'='*70}")
        print(f"{Fore.WHITE}  SOCKS ПРОКСИ (SOCKS4/5):")
        print(f"    1. Найти SOCKS прокси")
        print(f"    2. Посмотреть SOCKS прокси")
        print(f"\n  HTTP ПРОКСИ:")
        print(f"    3. Найти HTTP прокси")
        print(f"    4. Посмотреть HTTP прокси")
        print(f"\n  ОБЩИЕ:")
        print(f"    5. Выйти")
        print(f"{'='*70}\n")
        
        try:
            choice = input(f"{Fore.YELLOW}Выбор (1-5): {Fore.WHITE}").strip()
            
            if choice == '1':
                find_proxies("socks")
            elif choice == '2':
                view_proxies("socks")
            elif choice == '3':
                find_proxies("http")
            elif choice == '4':
                view_proxies("http")
            elif choice == '5':
                clear_screen()
                print(f"\n{Fore.CYAN}До свидания!\n")
                break
            else:
                print(f"\n{Fore.RED}Неверный пункт! Выберите 1-5\n")
                time.sleep(1)
        except KeyboardInterrupt:
            clear_screen()
            print(f"\n{Fore.YELLOW}Выход...\n")
            break
        except Exception as e:
            print(f"\n{Fore.RED}Ошибка: {e}\n")
            time.sleep(1)

if __name__ == "__main__":
    main_menu()
