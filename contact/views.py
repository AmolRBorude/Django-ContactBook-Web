from django.shortcuts import render, redirect
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth import login, authenticate, logout
from django import forms
from .models import ContactBook
from .forms import ContactBookForm, SearchForm
from django.db.models import Q
from django.contrib.auth.decorators import login_required  

# Contact form setup
class ContactBookForm(forms.ModelForm):
    class Meta:
        model = ContactBook
        fields = '__all__'
        exclude = ['user']

# -------------------- Authentication --------------------

def loginView(request):
    authenticationForm = AuthenticationForm()
    if request.method == 'POST':
        authenticationForm = AuthenticationForm(request, data=request.POST)
        if authenticationForm.is_valid():
            username = authenticationForm.cleaned_data["username"]
            password = authenticationForm.cleaned_data["password"]
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user=user)
                return redirect('index')
        else:
            print(authenticationForm.errors)
    return render(request, "login.html", {"authenticationForm": authenticationForm})


def registerView(request):
    userCreationForm = UserCreationForm()
    if request.method == 'POST':
        userCreationForm = UserCreationForm(request.POST)
        if userCreationForm.is_valid():
            user = userCreationForm.save()
            username = user.username
            password = request.POST.get("password1")
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user=user)
                return redirect('login')
        else:
            print(userCreationForm.errors)
    return render(request, "register.html", {"UserCreationForm": userCreationForm})


def logoutView(request):
    logout(request)
    return redirect('login')

# -------------------- Views that need login --------------------

@login_required(login_url='login')
def indexView(request):
    allContact = ContactBook.objects.filter(user=request.user).order_by("-created")
    searchForm = SearchForm()
    if request.method == 'POST':
        searchForm = SearchForm(request.POST)
        if searchForm.is_valid():
            search_term = request.POST.get("search")
            return redirect('search', search_term)
        else:
            print(searchForm.errors)
    return render(request, "index.html", {"allContact": allContact, "searchForm": searchForm})


@login_required(login_url='login')
def search(request, search_term):
    filteredData = ContactBook.objects.filter(
        Q(user=request.user),
        Q(mobile_number__icontains=search_term) | Q(person_name__icontains=search_term)
    )
    return render(request, "search.html", {"filteredData": filteredData})


@login_required(login_url='login')
def contactBookDetail(request, pk):
    contact = ContactBook.objects.get(id=pk, user=request.user)
    return render(request, "details.html", {"contact": contact})


@login_required(login_url='login')
def create(request):
    contactBookForm = ContactBookForm()
    if request.method == "POST":
        contactBookForm = ContactBookForm(request.POST, request.FILES)
        if contactBookForm.is_valid():
            contact = contactBookForm.save(commit=False)
            contact.user = request.user
            contact.save()
            return redirect("index") 
        else:
            print(contactBookForm.errors)
    return render(request, "create.html", {"contactBookForm": contactBookForm})
