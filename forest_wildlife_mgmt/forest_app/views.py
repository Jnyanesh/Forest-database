from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib import messages
from django.views.generic import CreateView, UpdateView, DeleteView, DetailView
from django.urls import reverse_lazy
from django.db.models import Count, Q
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.decorators import login_required, user_passes_test
import csv
from .forms import CSVImportForm
from .models import Animal, ForestZone,ConservationStatus
from django.shortcuts import get_object_or_404
from .forms import ForestZoneForm
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from .models import ConservationActivity
from .forms import ConservationActivityForm
from .models import Ranger
from .forms import RangerForm


# --- Home Page ---
def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            if user.is_active:
                login(request, user)
                return redirect('main_home')  # or your desired redirect
            else:
                messages.error(request, "Your account is disabled.")
        else:
            messages.error(request, "Invalid username or password.")

    return render(request, 'login.html')

@login_required
def main_home(request):
    return render(request, 'main_home.html')

def home(request):
    zones = ForestZone.objects.all()
    return render(request, 'home.html', {'zones': zones})

# --- Admin Permission Mixin ---
class AdminRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_staff

# --- Animal Views ---
class AnimalCreateView(LoginRequiredMixin, AdminRequiredMixin, CreateView):
    model = Animal
    fields = ['name', 'species', 'zone', 'conservation_status']
    template_name = 'animal_form.html'
    success_url = reverse_lazy('animal_list')

    def form_valid(self, form):
        messages.success(self.request, "Animal added successfully.")
        return super().form_valid(form)

class AnimalUpdateView(LoginRequiredMixin, AdminRequiredMixin, UpdateView):
    model = Animal
    fields = ['name', 'species', 'zone', 'conservation_status']
    template_name = 'animal_form.html'
    success_url = reverse_lazy('animal_list')

    def form_valid(self, form):
        messages.success(self.request, "Animal updated successfully.")
        return super().form_valid(form)

class AnimalDeleteView(LoginRequiredMixin, AdminRequiredMixin, DeleteView):
    model = Animal
    template_name = 'animal_confirm_delete.html'
    success_url = reverse_lazy('animal_list')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, "Animal deleted successfully.")
        return super().delete(request, *args, **kwargs)

class AnimalDetailView(DetailView):
    model = Animal
    template_name = 'animal_detail.html'

# --- Animal List + Search ---

from django.db.models import Q

def animal_list(request):
    query = request.GET.get('q')
    animals = Animal.objects.all()

    if query:
        animals = animals.filter(
            Q(name__icontains=query) |
            Q(species__icontains=query) |
            Q(conservation_status__name__icontains=query) |
            Q(zone__name__icontains=query)  # ✅ Fix: look into FK's name field
        )

    return render(request, 'animal_list.html', {'animals': animals, 'query': query})
# --- Animal List + Search ---

# --- Export CSV ---
def export_animals_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="animals.csv"'
    writer = csv.writer(response)
    writer.writerow(['Name', 'Species', 'Zone', 'Conservation Status'])

    for animal in Animal.objects.all():
        writer.writerow([animal.name, animal.species, animal.zone.name, animal.conservation_status])

    return response

# --- Export PDF ---
from reportlab.pdfgen import canvas

def export_animals_pdf(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="animals.pdf"'

    p = canvas.Canvas(response)
    p.setFont("Helvetica", 12)
    y = 800
    p.drawString(100, y, "Animals Report")

    y -= 30
    for animal in Animal.objects.all():
        line = f"{animal.name} | {animal.species} | {animal.zone.name} | {animal.conservation_status}"
        p.drawString(50, y, line)
        y -= 20
        if y < 50:
            p.showPage()
            y = 800

    p.showPage()
    p.save()
    return response

# --- Dashboard View ---
def dashboard(request):
    zone_data = ForestZone.objects.annotate(
        animal_count=Count('animal'),
        species_count=Count('animal__species', distinct=True)
    ).values('name', 'animal_count', 'species_count')

    species_data = Animal.objects.values('species').annotate(count=Count('id'))

    return render(request, 'dashboard.html', {
        'zone_data': list(zone_data),
        'species_data': list(species_data),
    })


# --- Map View ---
def zone_map(request):
    zones = ForestZone.objects.all()
    return render(request, 'zone_map.html', {'zones': zones})

# --- Import Animals via CSV ---
# forest_app/views.py
def import_animals(request):
    if request.method == 'POST':
        form = CSVImportForm(request.POST, request.FILES)
        if form.is_valid():
            file = request.FILES.get('file')
            if not file:
                messages.error(request, "No file was uploaded.")
                return redirect('import_animals')

            decoded = file.read().decode('utf-8').splitlines()
            reader = csv.DictReader(decoded)
            for row in reader:
                zone, _ = ForestZone.objects.get_or_create(
                    name=row['zone'],
                    defaults={
                        'latitude': row.get('latitude', ''),
                        'longitude': row.get('longitude', '')
                    }
                )

                # Get or create the ConservationStatus instance
                status, _ = ConservationStatus.objects.get_or_create(name=row['conservation_status'])

                Animal.objects.create(
                    name=row['name'],
                    species=row['species'],
                    conservation_status=status,  # Use the instance, not a string
                    zone=zone
                )
            messages.success(request, "Animals imported successfully.")
            return redirect('animal_list')
    else:
        form = CSVImportForm()

    return render(request, 'import_animals.html', {'form': form})

def add_forest_zone(request): 
    if request.method == 'POST':
        form = ForestZoneForm(request.POST)
        if form.is_valid():
            zone = form.save()
            return redirect('edit_forest_zone', pk=zone.pk)  # Redirect to edit page after save
    else:
        form = ForestZoneForm()
    return render(request, 'add_forest_zone.html', {'form': form})

def edit_forest_zone(request, pk):
    zone = get_object_or_404(ForestZone, pk=pk)
    if request.method == 'POST':
        form = ForestZoneForm(request.POST, instance=zone)
        if form.is_valid():
            form.save()
            return redirect('edit_forest_zone', pk=zone.pk)
    else:
        form = ForestZoneForm(instance=zone)
    return render(request, 'edit_forest_zone.html', {'form': form, 'zone': zone})

def zone_map(request):
    zones = ForestZone.objects.all()
    return render(request, 'zone_map.html', {'zones': zones})

def ranger_list(request):
    rangers = Ranger.objects.all()
    return render(request, 'ranger_list.html', {'rangers': rangers})

def ranger_add(request):
    if request.method == 'POST':
        form = RangerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('ranger_list')
    else:
        form = RangerForm()
    return render(request, 'ranger_form.html', {'form': form})

def ranger_edit(request, pk):
    ranger = get_object_or_404(Ranger, pk=pk)
    if request.method == 'POST':
        form = RangerForm(request.POST, instance=ranger)
        if form.is_valid():
            form.save()
            return redirect('ranger_list')
    else:
        form = RangerForm(instance=ranger)
    return render(request, 'ranger_form.html', {'form': form})

def ranger_delete(request, pk):
    ranger = get_object_or_404(Ranger, pk=pk)
    if request.method == 'POST':
        ranger.delete()
        return redirect('ranger_list')
    return render(request, 'ranger_confirm_delete.html', {'ranger': ranger})


def conservation_activity_list(request):
    activities = ConservationActivity.objects.all()
    context = {
        'activities': activities
    }
    return render(request, 'conservation_activity_list.html',context)


def conservation_activity_add(request):
    if request.method == 'POST':
        form = ConservationActivityForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Conservation Activity added successfully.")
            return redirect('conservation_activity_list')
    else:
        form = ConservationActivityForm()
    return render(request, 'conservation_activity_form.html', {'form': form, 'title': 'Add Conservation Activity'})

def conservation_activity_edit(request, pk):
    activity = get_object_or_404(ConservationActivity, pk=pk)
    if request.method == 'POST':
        form = ConservationActivityForm(request.POST, instance=activity)
        if form.is_valid():
            form.save()
            messages.success(request, "Conservation Activity updated successfully.")
            return redirect('conservation_activity_list')
    else:
        form = ConservationActivityForm(instance=activity)
    return render(request, 'conservation_activity_form.html', {'form': form, 'title': 'Edit Conservation Activity'})


def conservation_activity_delete(request, pk):
    activity = get_object_or_404(ConservationActivity, pk=pk)
    if request.method == 'POST':
        activity.delete()
        messages.success(request, "Conservation Activity deleted successfully.")
        return redirect('conservation_activity_list')
    return render(request, 'conservation_activity_confirm_delete.html', {'activity': activity})



