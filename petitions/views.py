from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import PetitionForm
from .models import Petition, Vote

# Create your views here.
def index(request):
    template_data = {}
    template_data['petitions'] = Petition.objects.all()
    return render(request, 'petitions/index.html', {'template_data': template_data})

def create(request):
    template_data = {}
    if request.method == 'POST':
        form = PetitionForm(request.POST)
        if form.is_valid():
            petition = Petition(
                name=form.cleaned_data['name'],
                description = form.cleaned_data['description'],
                user=request.user,
            )
            petition.save()
            return redirect('petitions.index')
        return redirect('petition.index')
    else:
        template_data['form'] = PetitionForm()
        return render(request, 'petitions/create.html', {'template_data': template_data})

def show(request, id):
    template_data = {}
    template_data['petition'] = Petition.objects.get(id=id)
    template_data['votes'] = Vote.objects.filter(petition=template_data['petition']).__len__
    template_data['already_voted'] = Vote.objects.filter(petition=template_data['petition'], user=request.user).exists()
    return render(request, 'petitions/show.html', {'template_data': template_data})

@login_required
def vote(request, id):
    if request.method == 'POST':
        petition = Petition.objects.get(id=id)
        if Vote.objects.filter(petition=petition, user=request.user).exists():
            messages.error(request, "You have already voted for this movie.")
            return redirect('petitions.show', id=id)
        vote = Vote()
        vote.petition = petition
        vote.user = request.user
        vote.save()
        return redirect('petitions.show', id=id)
    else:
        return redirect('petitions.show', id=id)