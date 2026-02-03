from django.urls import path
from . import views

urlpatterns = [
    # HOME PAGE
    path('', views.home, name='home'),

    # ADMIN
    path('admin-login/', views.admin_login, name='admin_login'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin-add-waste/', views.admin_add_waste, name='admin_add_waste'),
    path('admin-view-users/', views.admin_view_users, name='admin_view_users'),
    path('admin-users/', views.view_users, name='view_users'),
    path('mark-collected/<int:waste_id>/', views.mark_waste_collected, name='mark_waste_collected'),
    path('admin-logout/', views.admin_logout, name='admin_logout'),

    # USER
    path('register/', views.user_register, name='user_register'),
    path('login/', views.user_login, name='user_login'),
    path('dashboard/', views.user_dashboard, name='user_dashboard'),
    path('batch/', views.batch_page, name='batch_page'),
    path('collect/<int:waste_id>/', views.collect_waste, name='collect_waste'),
    path('logout/', views.user_logout, name='user_logout'),
]
