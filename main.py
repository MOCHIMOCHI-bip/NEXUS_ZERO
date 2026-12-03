import os
import json
import subprocess
from datetime import datetime
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt

# Import all modules
from device_tools import info_sistem, alat_cepat
from downloader import download_media
from scanner import scan_local_devices, scan_wifi_signals
from tidy_downloads import tidy_downloads

console = Console()

BANNER = (
    "[cyan]  _  _ ____ _  _ _  _    ____ ____ ____ ____ [/cyan]\n"
    "[cyan]  |\\ | |___  \\/  |  |    |___ |___ |__/  |  | [/cyan]\n"
    "[magenta]  | \\| |___ _/\\_ |__|    |    |___ |  \\  |__| [/magenta]\n"
    "[magenta]  ------------------------------------------- [/magenta]"
)

def get_realtime_status():
    """Mengambil status real-time waktu, baterai, dan Wi-Fi."""
    current_time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    
    # Status Baterai
    batt_str = "N/A"
    try:
        res = subprocess.run(["termux-battery-status"], capture_output=True, text=True, timeout=8)
        if res.returncode == 0:
            data = json.loads(res.stdout)
            pct = data.get('percentage', 'N/A')
            status = data.get('status', 'Unknown')
            batt_str = f"{pct}% ({status})"
    except Exception:
        pass

    # Status Wi-Fi
    wifi_str = "Tidak terhubung / Data Seluler"
    try:
        res = subprocess.run(["termux-wifi-connectioninfo"], capture_output=True, text=True, timeout=2)
        if res.returncode == 0:
            data = json.loads(res.stdout)
            supplicant_state = data.get('supplicant_state', '')
            if supplicant_state == 'COMPLETED':
                ssid = data.get('ssid')
                ip = data.get('ip')
                if ssid and ssid != "<unknown ssid>":
                    wifi_str = f"SSID: {ssid} (IP: {ip})"
                else:
                    wifi_str = "Terhubung (SSID tidak diketahui)"
            else:
                wifi_str = "Tidak terhubung / Data Seluler"
    except Exception:
        wifi_str = "Tidak terhubung / Data Seluler"

    return current_time, batt_str, wifi_str

def print_header():
    """Menampilkan banner ASCII cyan-ungu dan panel status real-time."""
    console.print(BANNER, justify="center")
    console.print("[bold magenta]=== NEXUS ZERO : ULTIMATE ANDROID AUTOMATION & UTILS ===[/bold magenta]", justify="center")
    console.print()
    
    current_time, batt, wifi = get_realtime_status()
    
    status_text = (
        f"[bold yellow]Waktu Sekarang :[/bold yellow] [green]{current_time}[/green]\n"
        f"[bold yellow]Baterai        :[/bold yellow] [green]{batt}[/green]\n"
        f"[bold yellow]Status Wi-Fi   :[/bold yellow] [green]{wifi}[/green]"
    )
    
    console.print(Panel(
        status_text,
        title="[bold cyan]STATUS REAL-TIME PERANGKAT[/bold cyan]",
        border_style="magenta",
        expand=False
    ))

def main():
    while True:
        os.system("clear")
        print_header()
        
        console.print(Panel(
            "[bold cyan][1][/bold cyan] [cyan]Informasi Sistem[/cyan]\n"
            "[bold cyan][2][/bold cyan] [magenta]Alat Cepat Perangkat[/magenta]\n"
            "[bold cyan][3][/bold cyan] [green]Downloader Media (yt-dlp)[/green]\n"
            "[bold cyan][4][/bold cyan] [yellow]Scan Jaringan & Wi-Fi[/yellow]\n"
            "[bold cyan][5][/bold cyan] [cyan]Rapikan Folder Download[/cyan]\n"
            "[bold cyan][6][/bold cyan] [magenta]Keluar[/magenta]",
            title="[bold magenta]MENU UTAMA[/bold magenta]",
            border_style="bold magenta",
            expand=False
        ))
        
        choice = Prompt.ask("\nPilih menu", choices=["1", "2", "3", "4", "5", "6"], default="6")
        
        if choice == "1":
            info_sistem()
        elif choice == "2":
            alat_cepat()
        elif choice == "3":
            download_media()
        elif choice == "4":
            while True:
                console.clear()
                console.print(Panel(
                    "[1] Scan Perangkat Lokal (ARP)\n"
                    "[2] Scan Sinyal Wi-Fi Sekitar\n"
                    "[3] Kembali ke Menu Utama",
                    title="[bold cyan]MENU SCANNER[/bold cyan]",
                    border_style="cyan",
                    expand=False
                ))
                sc = Prompt.ask("Pilih", choices=["1", "2", "3"], default="3")
                if sc == "1":
                    try:
                        scan_local_devices()
                    except Exception as e:
                        console.print(f"[bold red]Error: {e}[/bold red]")
                    Prompt.ask("\nTekan [bold cyan]Enter[/bold cyan] untuk kembali")
                elif sc == "2":
                    try:
                        scan_wifi_signals()
                    except Exception as e:
                        console.print(f"[bold red]Error: {e}[/bold red]")
                    Prompt.ask("\nTekan [bold cyan]Enter[/bold cyan] untuk kembali")
                elif sc == "3":
                    break
        elif choice == "5":
            console.print("\n[yellow]Menjalankan Tidy Downloads...[/yellow]")
            try:
                tidy_downloads(dry_run=False)
            except Exception as e:
                console.print(f"[bold red]Error: {e}[/bold red]")
            Prompt.ask("\nTekan [bold cyan]Enter[/bold cyan] untuk kembali")
        elif choice == "6":
            console.print("[bold cyan]Terima kasih telah menggunakan NEXUS ZERO![/bold cyan]")
            break

if __name__ == "__main__":
    main()
