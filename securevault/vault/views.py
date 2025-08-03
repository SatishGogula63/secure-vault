from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import PrivateKey
from .forms import AddKeyForm, DecryptForm
from cryptography.fernet import Fernet
import base64, hashlib

def get_fernet(passphrase):
    key = hashlib.sha256(passphrase.encode()).digest()
    return Fernet(base64.urlsafe_b64encode(key))

@login_required
def dashboard(request):
    keys = PrivateKey.objects.filter(owner=request.user)
    return render(request, 'securevault/dashboard.html', {'keys':keys})

@login_required
def add_key(request):
    if request.method == 'POST':
        form = AddKeyForm(request.POST)
        if form.is_valid():
            fernet = get_fernet(form.cleaned_data['passphrase'])
            encrypted = fernet.encrypt(form.cleaned_data['encrypted_value'].encode())
            obj = form.save(commit=False)
            obj.owner = request.user
            obj.encrypted_value = encrypted.decode()
            obj.save()
            return redirect('dashboard')
    else:
        form = AddKeyForm()
    return render(request, 'securevault/add_key.html', {'form':form})

@login_required
def decrypt_key(request, pk):
    keyobj = get_object_or_404(PrivateKey, pk=pk, owner=request.user)
    plaintext = None
    if request.method == 'POST':
        form = DecryptForm(request.POST)
        if form.is_valid():
            try:
                fernet = get_fernet(form.cleaned_data['passphrase'])
                plaintext = fernet.decrypt(keyobj.encrypted_value.encode()).decode()
            except:
                plaintext = 'Wrong passphrase!'
    else:
        form = DecryptForm()
    return render(request, 'securevault/decrypt.html', {'keyobj':keyobj, 'form':form,'plaintext':plaintext})

@login_required
def delete_key(request, pk):
    obj = get_object_or_404(PrivateKey, pk=pk, owner=request.user)
    obj.delete()
    return redirect('dashboard')
