from django.shortcuts import render, get_object_or_404, redirect
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from .models import Product, Customer, CATEGORY_CHOICES
from .forms import CustomerRegistrationForm, LoginForm, CustomerProfileForm
from django.contrib.auth.views import PasswordChangeView
from django.contrib.auth.forms import PasswordChangeForm


def home(request):
    return render(request, "app/home.html")


def about(request):
    return render(request, "app/about.html")


def Contact(request):
    return render(request, "app/contact.html")


class CategoryListView(View):
    def get(self, request):
        categories = [{'code': code, 'label': label} for code, label in CATEGORY_CHOICES]
        return render(request, "app/category_list.html", {"categories": categories})

class CategoryView(View):
    def get(self, request, val):
        products = Product.objects.filter(category=val)
        title = Product.objects.filter(category=val).values('title', 'pk')
        return render(request, "app/category.html", {"products": products, "title": title})


class ProductDetailView(View):
    def get(self, request, pk):
        product = get_object_or_404(Product, pk=pk)
        return render(request, "app/productdetail.html", {"product": product})


class CustomerRegistrationView(View):
    def get(self, request):
        form = CustomerRegistrationForm()
        return render(request, "app/customerregistration.html", {"form": form})

    def post(self, request):
        form = CustomerRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "User Registered Successfully!")
            return redirect('login')
        else:
            messages.warning(request, "Invalid Input Data")
        return render(request, "app/customerregistration.html", {"form": form})


class CustomerLoginView(View):
    def get(self, request):
        form = LoginForm()
        return render(request, "app/login.html", {"form": form})

    def post(self, request):
        form = LoginForm(request=request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f"Welcome {username}!")
                return redirect('/')
        messages.error(request, "Invalid username or password!")
        return render(request, "app/login.html", {"form": form})


class ProfileView(LoginRequiredMixin, View):
    def get(self, request):
        form = CustomerProfileForm()
        return render(request, "app/profile.html", {"form": form})

    def post(self, request):
        form = CustomerProfileForm(request.POST)
        if form.is_valid():
            reg = Customer(
                user=request.user,
                name=form.cleaned_data['name'],
                locality=form.cleaned_data['locality'],
                city=form.cleaned_data['city'],
                mobile=form.cleaned_data['mobile'],
                state=form.cleaned_data['state'],
                zipcode=form.cleaned_data['zipcode']
            )
            reg.save()
            messages.success(request, "Congratulations! Profile Saved Successfully!")
        else:
            messages.warning(request, "Invalid Input Data")
        return render(request, "app/profile.html", {"form": form})


class AddressView(LoginRequiredMixin, View):
    def get(self, request):
        addresses = Customer.objects.filter(user=request.user)
        return render(request, "app/address.html", {"addresses": addresses})


class UpdateAddressView(LoginRequiredMixin, View):
    def get(self, request, pk):
        customer = get_object_or_404(Customer, pk=pk, user=request.user)
        form = CustomerProfileForm(instance=customer)
        return render(request, "app/updateAddress.html", {"form": form, "pk": pk})

    def post(self, request, pk):
        customer = get_object_or_404(Customer, pk=pk, user=request.user)
        form = CustomerProfileForm(request.POST, instance=customer)
        if form.is_valid():
            form.save()
            messages.success(request, "Address updated successfully.")
            return redirect('address')
        messages.warning(request, "Invalid input data")
        return render(request, "app/updateAddress.html", {"form": form, "pk": pk})


class ChangePasswordView(LoginRequiredMixin, PasswordChangeView):
    template_name = 'app/changepassword.html'
    success_url = '/passwordchangedone/'


class PasswordChangeDoneView(LoginRequiredMixin, View):
    def get(self, request):
        return render(request, "app/passewordchangedone.html")