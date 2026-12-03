import os
import shutil
import argparse

def tidy_downloads(dry_run=True):
    download_path = "/sdcard/Download"
    
    # Pemetaan ekstensi ke subfolder
    categories = {
        "Gambar": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"],
        "Video": [".mp4", ".mkv", ".mov", ".avi", ".3gp"],
        "Audio": [".mp3", ".wav", ".flac", ".m4a", ".ogg"],
        "Dokumen": [".pdf", ".docx", ".doc", ".xlsx", ".pptx", ".txt", ".pdf"],
        "APK": [".apk"]
    }

    if not os.path.exists(download_path):
        print(f"Error: Direktori {download_path} tidak ditemukan.")
        return

    print(f"--- Mode {'Dry-Run' if dry_run else 'Execution'} ---")
    
    for filename in os.listdir(download_path):
        filepath = os.path.join(download_path, filename)
        
        # Lewati jika itu adalah direktori
        if os.path.isdir(filepath):
            continue
            
        file_ext = os.path.splitext(filename)[1].lower()
        target_folder = None
        
        for folder, extensions in categories.items():
            if file_ext in extensions:
                target_folder = folder
                break
        
        if target_folder:
            target_dir = os.path.join(download_path, target_folder)
            
            if not dry_run and not os.path.exists(target_dir):
                os.makedirs(target_dir)
                
            destination = os.path.join(target_dir, filename)
            
            # Cek jika file sudah ada untuk menghindari penimpaan
            if os.path.exists(destination):
                print(f"[SKIP] {filename} sudah ada di {target_folder}")
                continue
                
            if dry_run:
                print(f"[DRY-RUN] Akan memindahkan: {filename} -> {target_folder}/")
            else:
                try:
                    shutil.move(filepath, destination)
                    print(f"[MOVED] {filename} -> {target_folder}/")
                except Exception as e:
                    print(f"[ERROR] Gagal memindahkan {filename}: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Tidy up Downloads folder.")
    parser.add_argument("--run", action="store_true", help="Jalankan pemindahan file secara nyata.")
    args = parser.parse_args()
    
    tidy_downloads(dry_run=not args.run)
