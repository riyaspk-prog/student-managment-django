from django.contrib import admin
from django.urls import path
from students import views  # Import your views layer cleanly

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Points to def dashboard(request)
    path('dashboard/', views.dashboard, name='dashboard'),
    
    # Line 9 fix: points to def registry(request)
    path('registry/', views.registry, name='registry'),
    
    # Points to def analytics_view(request)
    path('analytics/', views.analytics_view, name='analytics'),
    
    # Points to def settings_view(request)
    path('settings/', views.settings_view, name='settings'),
]