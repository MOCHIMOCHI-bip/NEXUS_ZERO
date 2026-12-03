import os
import json
import subprocess
import shutil
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.prompt import Prompt

console = Console()

def get_battery_info():
    """Mengambil status baterai perangkat via Termux:API."""
    try:
        result = subprocess.run(["termux-battery-status"], capture_output=True, text=True, check=True)
        data = json.loads(result.stdout)
        return {
            "Persentase": f"{data.get('percentage', 'N/A')}%",
            "Status": data.get('status', 'N/A'),
            "Kesehatan": data.get('health', 'N/A'),
            "Suhu": f"{data.get('temperature', 'N/A')}°C",
            "Sumber Daya": data.get('plugged', 'N/A')
        }
    except Exception:
        return {"Status": "Gagal mengambil info baterai (Pastikan Termux:API terpasang)"}

def get_ram_info():
    """Mengambil informasi RAM dari /proc/meminfo."""
    try:
        with open('/proc/meminfo', 'r') as f:
            lines = f.readlines()
        meminfo = {}
        for line in lines:
            parts = line.split(':')
            if len(parts) == 2:
                key = parts[0].strip()
                val = parts[1].strip().split()[0]
                meminfo[key] = int(val)
        total = meminfo.get('MemTotal', 0) / 1024 / 1024  # GB
        free = meminfo.get('MemAvailable', meminfo.get('MemFree', 0)) / 1024 / 1024  # GB
        used = total - free
        return f"Total: {total:.2f} GB | Digunakan: {used:.2f} GB | Tersedia: {free:.2f} GB"
    except Exception:
        return "Tidak tersedia"

def get_storage_info():
    """Mengambil informasi penyimpanan /sdcard menggunakan shutil."""
    try:
        total, used, free = shutil.disk_usage('/sdcard')
        total_gb = total / (1024**3)
        used_gb = used / (1024**3)
        free_gb = free / (1024**3)
        return f"Total: {total_gb:.2f} GB | Digunakan: {used_gb:.2f} GB | Tersedia: {free_gb:.2f} GB"
    except Exception:
        return "Tidak tersedia (/sdcard)"

def get_telephony_info():
    """Mengambil informasi operator seluler via Termux:API."""
    try:
        result = subprocess.run(["termux-telephony-deviceinfo"], capture_output=True, text=True, check=True)
        data = json.loads(result.stdout)
        if isinstance(data, list) and len(data) > 0:
            data = data[0]
        operator = data.get('network_operator_name') or data.get('sim_operator_name') or 'N/A'
        network_type = data.get('network_type') or 'N/A'
        phone_type = data.get('phone_type') or 'N/A'
        return f"Operator: {operator} | Tipe Jaringan: {network_type} | Tipe Telepon: {phone_type}"
    except Exception:
        return "Izin READ_PHONE_STATE belum diberikan / Tidak tersedia"

def info_sistem():
    """1) Menampilkan status baterai, RAM, penyimpanan /sdcard, dan info operator seluler dalam tabel."""
    console.print("\n[bold cyan]Mengumpulkan Informasi Sistem & Perangkat...[/bold cyan]")
    
    table = Table(title="[bold yellow]INFORMASI SISTEM & PERANGKAT[/bold yellow]", border_style="cyan")
    table.add_column("Komponen", style="bold magenta", width=22)
    table.add_column("Detail / Status", style="green")
    
    # Baterai
    batt = get_battery_info()
    if isinstance(batt, dict):
        batt_str = f"Persentase: {batt.get('Persentase')}, Status: {batt.get('Status')}, Suhu: {batt.get('Suhu')}, Sehat: {batt.get('Kesehatan')}"
    else:
        batt_str = str(batt)
    table.add_row("Baterai", batt_str)
    
    # RAM
    table.add_row("RAM (Memori)", get_ram_info())
    
    # Penyimpanan /sdcard
    table.add_row("Penyimpanan (/sdcard)", get_storage_info())
    
    # Operator Seluler
    table.add_row("Operator Seluler", get_telephony_info())
    
    console.print(table)
    Prompt.ask("\nTekan [bold cyan]Enter[/bold cyan] untuk kembali")

def alat_cepat():
    """2) Menu toggle senter (termux-torch on/off), baca clipboard (termux-clipboard-get), dan teks ke suara (termux-tts-speak)."""
    while True:
        console.clear()
        console.print(Panel(
            "[1] Toggle Senter (On / Off)\n"
            "[2] Baca Clipboard\n"
            "[3] Teks ke Suara (TTS)\n"
            "[4] Kembali",
            title="[bold yellow]MENU ALAT CEPAT (QUICK TOOLS)[/bold yellow]",
            border_style="magenta",
            expand=False
        ))
        
        choice = Prompt.ask("\nPilih alat", choices=["1", "2", "3", "4"], default="4")
        
        if choice == "1":
            action = Prompt.ask("Pilih status senter", choices=["on", "off"], default="on")
            try:
                subprocess.run(["termux-torch", action], check=True)
                console.print(f"[bold green]Senter berhasil diubah ke: {action.upper()}[/bold green]")
            except Exception as e:
                console.print(f"[bold red]Gagal mengubah senter: {e}. Pastikan Termux:API terpasang.[/bold red]")
            Prompt.ask("\nTekan [bold cyan]Enter[/bold cyan] untuk lanjut")
            
        elif choice == "2":
            try:
                res = subprocess.run(["termux-clipboard-get"], capture_output=True, text=True, check=True)
                clipboard_text = res.stdout.strip()
                console.print(Panel(clipboard_text if clipboard_text else "[italic]Clipboard kosong[/italic]", title="[bold cyan]Isi Clipboard[/bold cyan]", border_style="cyan"))
            except Exception as e:
                console.print(f"[bold red]Gagal membaca clipboard: {e}[/bold red]")
            Prompt.ask("\nTekan [bold cyan]Enter[/bold cyan] untuk lanjut")
            
        elif choice == "3":
            text = Prompt.ask("Masukkan teks yang ingin diucapkan (TTS)")
            if text:
                try:
                    subprocess.run(["termux-tts-speak", text], check=True)
                    console.print("[bold green]Berhasil memutar suara teks.[/bold green]")
                except Exception as e:
                    console.print(f"[bold red]Gagal menjalankan TTS: {e}[/bold red]")
            Prompt.ask("\nTekan [bold cyan]Enter[/bold cyan] untuk lanjut")
            
        elif choice == "4":
            break

if __name__ == "__main__":
    while True:
        console.clear()
        console.print(Panel(
            "[1] Informasi Sistem (info_sistem)\n"
            "[2] Alat Cepat (alat_cepat)\n"
            "[3] Keluar",
            title="[bold cyan]TEST MENU DEVICE TOOLS[/bold cyan]",
            border_style="cyan",
            expand=False
        ))
        c = Prompt.ask("Pilih", choices=["1", "2", "3"], default="3")
        if c == "1":
            info_sistem()
        elif c == "2":
            alat_cepat()
        elif c == "3":
            break
