from django.urls import path
from django.contrib import admin
from django.contrib.auth import views as auth_views



from .views import (
    main_home,
    home,
    animal_list,
    AnimalCreateView,
    AnimalUpdateView,
    AnimalDeleteView,
    dashboard,
    export_animals_csv,
    export_animals_pdf,
    AnimalDetailView,
    import_animals,
    add_forest_zone,
    edit_forest_zone,
    zone_map,
    ranger_list,
    ranger_add,
    ranger_delete,
    ranger_edit,
    conservation_activity_list,
    conservation_activity_add,
    conservation_activity_edit,
    conservation_activity_delete,
    user_login
)


urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/', user_login, name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
    path('', main_home, name='main_home'), 
    path('zones/', home, name='forestzone_home'),
    path('animals/', animal_list, name='animal_list'),
    path('animals/add/', AnimalCreateView.as_view(), name='animal_add'),
    path('animals/<int:pk>/edit/', AnimalUpdateView.as_view(), name='animal_edit'),
    path('animals/<int:pk>/delete/', AnimalDeleteView.as_view(), name='animal_delete'),
    path('dashboard/', dashboard, name='dashboard'),
    path('export/csv/', export_animals_csv, name='export_animals_csv'),
    path('export/pdf/', export_animals_pdf, name='export_animals_pdf'),
    path('animals/<int:pk>/', AnimalDetailView.as_view(), name='animal_detail'),
    path('animals/import/', import_animals, name='import_animals'),
    path('zones/add/', add_forest_zone, name='add_forest_zone'),
    path('zones/edit/<int:pk>/', edit_forest_zone, name='edit_forest_zone'),
    path('zones/map/', zone_map, name='zone_map'),
    path('rangers/', ranger_list, name='ranger_list'),
    path('rangers/add/', ranger_add, name='ranger_add'),
    path('rangers/<int:pk>/edit/', ranger_edit, name='ranger_edit'),
    path('rangers/<int:pk>/delete/', ranger_delete, name='ranger_delete'),
    path('conservation/', conservation_activity_list, name='conservation_activity_list'),
    path('conservation/add/', conservation_activity_add, name='conservation_activity_add'),
    path('conservation/<int:pk>/edit/', conservation_activity_edit, name='conservation_activity_edit'),
    path('conservation/<int:pk>/delete/', conservation_activity_delete, name='conservation_activity_delete'),

]

