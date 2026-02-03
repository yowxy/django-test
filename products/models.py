from django.db import models

class Kategori(models.Model):
    id_kategori = models.AutoField(primary_key=True)
    nama_kategori = models.CharField(max_length=100)

    def __str__(self):
        return self.nama_kategori

    class Meta:
        db_table = 'Kategori'

class Status(models.Model):
    id_status = models.AutoField(primary_key=True)
    nama_status = models.CharField(max_length=100)

    def __str__(self):
        return self.nama_status

    class Meta:
        db_table = 'Status'

class Produk(models.Model):
    # Using IntegerField for ID as per API sample '6'.
    # If API sends non-int, this might fail, but requirement implies standard ID.
    id_produk = models.IntegerField(primary_key=True) 
    nama_produk = models.CharField(max_length=255)
    harga = models.DecimalField(max_digits=15, decimal_places=0)
    
    # ForeignKey creates fieldname_id column automatically
    kategori = models.ForeignKey(Kategori, on_delete=models.CASCADE)
    status = models.ForeignKey(Status, on_delete=models.CASCADE)

    def __str__(self):
        return self.nama_produk

    class Meta:
        db_table = 'Produk'
