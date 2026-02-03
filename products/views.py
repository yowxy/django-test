from django.shortcuts import render, redirect, get_object_or_404
from .models import Produk
from .forms import ProductForm

def product_list(request):
    # Requirement: Show "bisa dijual" by default.
    # I'll allow showing all via GET parameter for debugging/admin completeness.
    if request.GET.get('mode') == 'all':
        products = Produk.objects.select_related('kategori', 'status').all()
        mode = 'all'
    else:
        products = Produk.objects.select_related('kategori', 'status').filter(status__nama_status='bisa dijual')
        mode = 'filter'
    
    return render(request, 'products/list.html', {'products': products, 'mode': mode})

def product_add(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('product_list')
    else:
        form = ProductForm()
    return render(request, 'products/form.html', {'form': form, 'title': 'Tambah Produk'})

def product_edit(request, pk):
    product = get_object_or_404(Produk, pk=pk)
    if request.method == 'POST':
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            return redirect('product_list')
    else:
        form = ProductForm(instance=product)
    return render(request, 'products/form.html', {'form': form, 'title': 'Edit Produk'})

def product_delete(request, pk):
    product = get_object_or_404(Produk, pk=pk)
    product.delete()
    return redirect('product_list')
