from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from cities.forms import CityForm
from cities.models import City

__all__ = (
    'CityListView', 'home', 'CityDetailView', 'CityCreateView', 'CityUpdateView', 'CityDeleteView'
)

# Create your views here.
def home(request, pk=None):
    if request.method == 'POST':
        form = CityForm(request.POST)
        if form.is_valid():
            form.save()
        cities = City.objects.all()
        context = {'cities': cities, 'form': CityForm()}
        return render(request, 'cities/home.html', context)
        # city = get_object_or_404(City, id=pk)
        # context = {'city': city}
        # return render(request, 'cities/home.html', context)

    cities = City.objects.all()
    context = {'cities': cities, 'form': CityForm()}
    return render(request, 'cities/home.html', context)

class CityListView(ListView):
    model = City
    template_name = 'cities/home.html'
    context_object_name = 'cities'

class CityDetailView(DetailView):
    model = City
    template_name = 'cities/detail.html'
    context_object_name = 'city'

class CityCreateView(CreateView):
    model = City
    template_name = 'cities/create.html'
    form_class = CityForm
    success_url = reverse_lazy('cities:home')

class CityUpdateView(UpdateView):
    model = City
    template_name = 'cities/update.html'
    form_class = CityForm
    success_url = reverse_lazy('cities:home')

class CityDeleteView(DeleteView):
    model = City
    template_name = 'cities/delete.html'
    success_url = reverse_lazy('cities:home')
