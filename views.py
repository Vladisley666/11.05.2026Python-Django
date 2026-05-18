from django.shortcuts import render, redirect, get_object_or_404
from .models import Restaurant
from .forms import RestaurantForm

def restaurant_list(request):
    query = request.GET.get('q', '').strip()
    if query:
        # Пошук за спеціалізацією (нечутливий до регістру)
        restaurants = Restaurant.objects.filter(specialization__icontains=query)
    else:
        restaurants = Restaurant.objects.all()
    
    return render(request, 'restaurants/list.html', {
        'restaurants': restaurants,
        'query': query
    })

def restaurant_add(request):
    if request.method == "POST":
        form = RestaurantForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('restaurant_list')
    else:
        form = RestaurantForm()
    return render(request, 'restaurants/form.html', {'form': form, 'title': 'Додати новий ресторан'})

def restaurant_edit(request, pk):
    restaurant = get_object_or_404(Restaurant, pk=pk)
    if request.method == "POST":
        form = RestaurantForm(request.POST, instance=restaurant)
        if form.is_valid():
            form.save()
            return redirect('restaurant_list')
    else:
        form = RestaurantForm(instance=restaurant)
    return render(request, 'restaurants/form.html', {'form': form, 'title': 'Редагувати ресторан'})

def restaurant_delete(request, pk):
    restaurant = get_object_or_404(Restaurant, pk=pk)
    if request.method == "POST":
        restaurant.delete()
        return redirect('restaurant_list')
    return render(request, 'restaurants/confirm_delete.html', {'restaurant': restaurant})