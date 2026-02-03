from django import forms
from django.db import models
from .models import Produk

class ProductForm(forms.ModelForm):
    class Meta:
        model = Produk
        # id_produk is auto-handled if we let Django do it, but we set it as Primary Key manually.
        # If user adds a product, do they assume ID is auto?
        # My model has `id_produk = IntegerField(primary_key=True)`.
        # This means it is NOT AutoField. User MUST provide ID?
        # This is tricky.
        # "Buat fitur untuk edit, tambah..."
        # If I want auto-increment for new items, I should have used AutoField.
        # But I used IntegerField to match API.
        # Solution: Change `id_produk` to `AutoField` in `models.py`?
        # If I change it now, I need to migrate.
        # Or I can hide it and generate it manually (max + 1).
        # Let's check if the API IDs are sequential. Sample '6', '7'.
        # I'll stick to `AutoField` for EASIER 'Add' implementation.
        # But wait, I already migrated.
        # I will check if I can modify the model logic to simple `AutoField` and mapped `api_id`. 
        # But for now, to avoid migration mess in a short test, I will handle ID generation in the view or form if it's new.
        # Actually, "id_produk" in the table implies I should be able to set it? Or it's just the ID.
        # If I use `AutoField`, it handles it.
        # I should have used `id_produk = AutoField(primary_key=True)`.
        # Is it too late? I can modify models.py and make migrations.
        # SQLite supports it.
        # Let's Try to switch `id_produk` to `AutoField`.
        # If I do this, existing IDs '6', '7' from import might conflict if the sequence isn't updated.
        # Better: keep IntegerField, and in `save()` or Form calculate a new ID if missing.
        
        fields = ['nama_produk', 'harga', 'kategori', 'status']

    def save(self, commit=True):
        instance = super().save(commit=False)
        if not instance.id_produk:
            # Generate new ID
            max_id = Produk.objects.aggregate(models.Max('id_produk'))['id_produk__max']
            instance.id_produk = (max_id or 0) + 1
        if commit:
            instance.save()
        return instance

    def clean_nama_produk(self):
        nama = self.cleaned_data.get('nama_produk')
        if not nama:
            raise forms.ValidationError("Nama Produk harus diisi")
        return nama

    def clean_harga(self):
        harga = self.cleaned_data.get('harga')
        # DecimalField handles formatting, but we can double check logic
        if harga is None:
             raise forms.ValidationError("Harga harus diisi")
        return harga
