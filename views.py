from django.shortcuts import render, redirect, get_object_or_404
from .models import Country
from .forms import CountryForm

def country_list(request):
    query = request.GET.get('q', '').strip()
    if query:
        # Пошук за назвою континенту
        countries = Country.objects.filter(continent__icontains=query)
    else:
        countries = Country.objects.all()
    
    return render(request, 'countries/list.html', {
        'countries': countries,
        'query': query
    })

def country_add(request):
    if request.method == "POST":
        form = CountryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('country_list')
    else:
        form = CountryForm()
    return render(request, 'countries/form.html', {'form': form, 'title': 'Додати країну'})

def country_edit(request, pk):
    country = get_object_or_404(Country, pk=pk)
    if request.method == "POST":
        form = CountryForm(request.POST, instance=country)
        if form.is_valid():
            form.save()
            return redirect('country_list')
    else:
        form = CountryForm(instance=country)
    return render(request, 'countries/form.html', {'form': form, 'title': 'Редагувати дані про країну'})

def country_delete(request, pk):
    country = get_object_or_404(Country, pk=pk)
    if request.method == "POST":
        country.delete()
        return redirect('country_list')
    return render(request, 'countries/confirm_delete.html', {'country': country})