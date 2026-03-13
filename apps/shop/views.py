from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_POST
from .models import ShopItem, Purchase

@login_required
def shop_list(request):
    items = ShopItem.objects.all()
    my_purchases = Purchase.objects.filter(user=request.user).values_list('item_id', flat=True)
    return render(request, 'shop/list.html', {
        'items': items,
        'my_purchases': list(my_purchases),
        'user_points': request.user.points,
    })

@login_required
@require_POST
def buy_item(request, pk):
    item = get_object_or_404(ShopItem, pk=pk)
    if request.user.points < item.points_cost:
        messages.error(request, f'포인트가 부족해요. 필요: {item.points_cost}p, 현재: {request.user.points}p')
        return redirect('shop:list')
    if Purchase.objects.filter(user=request.user, item=item).exists():
        messages.warning(request, '이미 구매한 아이템이에요!')
        return redirect('shop:list')
    request.user.points -= item.points_cost
    request.user.save(update_fields=['points'])
    Purchase.objects.create(user=request.user, item=item, points_used=item.points_cost)
    messages.success(request, f'"{item.name}" 구매 완료! 🎉')
    return redirect('shop:list')
