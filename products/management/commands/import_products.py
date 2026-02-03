from django.core.management.base import BaseCommand
import requests
import hashlib
from datetime import datetime
from products.models import Produk, Kategori, Status

class Command(BaseCommand):
    help = 'Import products from API'

    def handle(self, *args, **kwargs):
        url = "https://recruitment.fastprint.co.id/tes/api_tes_programmer"
        
        # Dynamic Auth
        now = datetime.now()
        day = now.strftime('%d')
        month = now.strftime('%m')
        year = now.strftime('%y') 
        
        # Username: tesprogrammerDDMMYYC15
        username = f"tesprogrammer{day}{month}{year}C15"
        
        # Password: bisacoding-DD-MM-YY
        password_str = f"bisacoding-{day}-{month}-{year}"
        password_md5 = hashlib.md5(password_str.encode()).hexdigest()

        self.stdout.write(f"Auth: {username} / {password_str}")

        data = {
            'username': username,
            'password': password_md5
        }

        self.stdout.write("Fetching data...")
        try:
            response = requests.post(url, data=data)
        except Exception as e:
             self.stdout.write(self.style.ERROR(f"Connection Failed: {e}"))
             return
        
        if response.status_code != 200:
            self.stdout.write(self.style.ERROR(f'Failed to fetch API: Status {response.status_code}'))
            return

        try:
            json_data = response.json()
        except:
             self.stdout.write(self.style.ERROR('Invalid JSON response'))
             return

        if json_data.get('error') != 0:
             # Even if error is not 0, sometimes check data?
             # But usually 0 is success.
             self.stdout.write(self.style.ERROR(f"API Error Code: {json_data.get('error')}"))
             # Proceeding anyway if data exists just in case
             if not json_data.get('data'):
                 return

        items = json_data.get('data', [])
        self.stdout.write(f"Found {len(items)} items. Processing...")

        count = 0
        for item in items:
            try:
                # API keys: 'id_produk', 'nama_produk', 'kategori', 'harga', 'status'
                if 'id_produk' not in item:
                    continue

                kat_name = item.get('kategori', 'Uncategorized')
                stat_name = item.get('status', 'Unknown')
                
                kategori_obj, _ = Kategori.objects.get_or_create(nama_kategori=kat_name)
                status_obj, _ = Status.objects.get_or_create(nama_status=stat_name)
                
                pid_str = item.get('id_produk')
                if not pid_str.isdigit():
                    continue
                pid = int(pid_str)
                
                nama = item.get('nama_produk')
                harga_str = item.get('harga')
                if not harga_str.isdigit():
                    harga = 0
                else:
                    harga = int(harga_str)
                
                Produk.objects.update_or_create(
                    id_produk=pid,
                    defaults={
                        'nama_produk': nama,
                        'harga': harga,
                        'kategori': kategori_obj,
                        'status': status_obj
                    }
                )
                count += 1
            except Exception as e:
                self.stdout.write(self.style.WARNING(f"Error import item {item}: {e}"))

        self.stdout.write(self.style.SUCCESS(f'Successfully imported/updated {count} products'))
