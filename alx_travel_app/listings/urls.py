from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# Create a router and register our viewsets with it
router = DefaultRouter()
router.register(r'bookings', views.BookingViewSet, basename='booking')

urlpatterns = [
    # Listings endpoints
    path('listings/', views.listing_list, name='listing-list'),
    path('listings/<int:pk>/', views.listing_detail, name='listing-detail'),
    
    # Booking endpoints
    path('bookings/', views.create_booking, name='create-booking'),
    
    # Payment endpoints
    path('payments/initiate/', views.initiate_payment, name='initiate-payment'),
    path('payments/verify/', views.verify_payment, name='verify-payment'),
    path('payments/<uuid:payment_reference>/', views.payment_status, name='payment-status'),
    path('payments/user/', views.user_payments, name='user-payments'),
    
    # ViewSet URLs
    path('', include(router.urls)),
]

