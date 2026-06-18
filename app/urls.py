from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views
from .forms import MyPasswordResetForm
from app.views import ChangePasswordView

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.Contact, name='contact'),
    path('category/', views.CategoryListView.as_view(), name='category-list'),
    path('category/<str:val>/', views.CategoryView.as_view(), name='category'),
    path('product-detail/<int:pk>/', views.ProductDetailView.as_view(), name='product-detail'),
    path('profile/', views.ProfileView.as_view(), name='profile'),
    path('address/', views.AddressView.as_view(), name='address'),
    path('updateAddress/<int:pk>/', views.UpdateAddressView.as_view(), name='updateAddress'),
    path('changepassword/', ChangePasswordView.as_view(), name='changepassword'),

    # login and registration
    path('registration/', views.CustomerRegistrationView.as_view(), name='registration'),
    path('accounts/login/', views.CustomerLoginView.as_view(), name='login'),
    path('account/logout/', auth_views.LogoutView.as_view(template_name='app/login.html'), name='logout'),
    path('password-reset/', auth_views.PasswordResetView.as_view(
        form_class=MyPasswordResetForm,
        template_name='registration/password_reset_form.html',
        success_url='/password-reset/done/'),
        name='password-reset'),
    path('passwordchange/', auth_views.PasswordChangeView.as_view(
        template_name='registration/password_change_form.html',
        success_url='/'),
        name='passwordchange'),
    path('passwordchangedone/', views.PasswordChangeDoneView.as_view(), name='passwordchangedone'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)