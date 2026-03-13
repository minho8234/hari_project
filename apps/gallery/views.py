from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import GalleryItem

@login_required
def gallery_list(request):
    gtype = request.GET.get('type', '')
    items = GalleryItem.objects.all()
    if gtype:
        items = items.filter(item_type=gtype)
    # Filter premium for non-pro users
    if request.user.plan == 'free':
        items = items.filter(is_premium=False)
    return render(request, 'gallery/list.html', {'items': items, 'active_type': gtype})

@login_required
def gallery_detail(request, pk):
    item = get_object_or_404(GalleryItem, pk=pk)
    if item.is_premium and request.user.plan == 'free':
        return render(request, 'gallery/premium_lock.html', {'item': item})
    return render(request, 'gallery/detail.html', {'item': item})
