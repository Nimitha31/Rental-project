from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from .models import Property, PropertyImage
from .forms import PropertyForm

def home(request):
    properties = Property.objects.all()
    return render(request, 'owner/properties.html', {'properties': properties})


def single(request, i):
    property = get_object_or_404(Property, id=i)
    return render(request, 'owner/singleproperty.html', {'property': property})


@login_required
def createproperty(request):
    form = PropertyForm()

    if request.method == 'POST':
        form = PropertyForm(request.POST, request.FILES)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.owner = request.user
            obj.save()

            for img in request.FILES.getlist('images'):
                PropertyImage.objects.create(
                    property=obj,
                    image=img
                )

            return redirect('home')

    return render(request, 'owner/create_property.html', {'form': form})



@login_required
def updateproperty(request, i):
    property = get_object_or_404(Property, id=i)

    if property.owner != request.user:
        return HttpResponseForbidden()

    form = PropertyForm(instance=property)

    if request.method == 'POST':
        form = PropertyForm(request.POST, request.FILES, instance=property)
        if form.is_valid():
            form.save()
            return redirect('home')

    return render(request, 'owner/create_property.html', {'form': form})


@login_required
def deleteproperty(request, i):
    property = get_object_or_404(Property, id=i)

    if property.owner != request.user:
        return HttpResponseForbidden()

    if request.method == 'POST':
        property.delete()
        return redirect('home')

    return render(request, 'owner/deleteproperty.html', {'obj': property})
